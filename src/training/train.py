"""
训练脚本
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.tensorboard import SummaryWriter
import argparse
import yaml
import os
import sys
from tqdm import tqdm
from pathlib import Path

# 添加项目根目录到路径
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.models.cnn_model import get_model
from src.data.dataloader import get_dataloaders
from src.utils.metrics import calculate_accuracy
from src.utils.logger import setup_logger


class Trainer:
    """训练器类"""
    
    def __init__(self, config):
        """
        初始化训练器
        
        Args:
            config (dict): 配置字典
        """
        self.config = config
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        
        # 设置日志
        self.logger = setup_logger('training', config['log_dir'])
        self.writer = SummaryWriter(config['log_dir'])
        
        # 加载模型
        self.model = get_model(
            config['model']['name'],
            num_classes=config['model']['num_classes']
        ).to(self.device)
        
        # 定义损失函数
        self.criterion = nn.CrossEntropyLoss()
        
        # 定义优化器
        self.optimizer = optim.Adam(
            self.model.parameters(),
            lr=config['training']['learning_rate'],
            weight_decay=config['training']['weight_decay']
        )
        
        # 学习率调度器
        self.scheduler = optim.lr_scheduler.ReduceLROnPlateau(
            self.optimizer,
            mode='min',
            patience=config['training']['patience'],
            factor=0.5
        )
        
        # 加载数据
        self.dataloaders = get_dataloaders(
            config['data']['data_dir'],
            batch_size=config['training']['batch_size'],
            num_workers=config['training']['num_workers']
        )
        
        self.best_val_loss = float('inf')
        self.best_val_acc = 0.0
        
    def train_epoch(self, epoch):
        """
        训练一个epoch
        
        Args:
            epoch (int): 当前epoch数
            
        Returns:
            tuple: (平均损失, 准确率)
        """
        self.model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        pbar = tqdm(self.dataloaders['train'], desc=f'Epoch {epoch+1}')
        for batch_idx, (inputs, targets) in enumerate(pbar):
            inputs, targets = inputs.to(self.device), targets.to(self.device)
            
            # 前向传播
            self.optimizer.zero_grad()
            outputs = self.model(inputs)
            loss = self.criterion(outputs, targets)
            
            # 反向传播
            loss.backward()
            self.optimizer.step()
            
            # 统计
            running_loss += loss.item()
            _, predicted = outputs.max(1)
            total += targets.size(0)
            correct += predicted.eq(targets).sum().item()
            
            # 更新进度条
            pbar.set_postfix({
                'loss': running_loss / (batch_idx + 1),
                'acc': 100. * correct / total
            })
        
        epoch_loss = running_loss / len(self.dataloaders['train'])
        epoch_acc = 100. * correct / total
        
        return epoch_loss, epoch_acc
    
    def validate(self, epoch):
        """
        验证模型
        
        Args:
            epoch (int): 当前epoch数
            
        Returns:
            tuple: (平均损失, 准确率)
        """
        self.model.eval()
        running_loss = 0.0
        correct = 0
        total = 0
        
        with torch.no_grad():
            for inputs, targets in tqdm(self.dataloaders['val'], desc='Validating'):
                inputs, targets = inputs.to(self.device), targets.to(self.device)
                
                outputs = self.model(inputs)
                loss = self.criterion(outputs, targets)
                
                running_loss += loss.item()
                _, predicted = outputs.max(1)
                total += targets.size(0)
                correct += predicted.eq(targets).sum().item()
        
        val_loss = running_loss / len(self.dataloaders['val'])
        val_acc = 100. * correct / total
        
        return val_loss, val_acc
    
    def save_checkpoint(self, epoch, val_loss, val_acc, is_best=False):
        """
        保存模型检查点
        
        Args:
            epoch (int): 当前epoch数
            val_loss (float): 验证损失
            val_acc (float): 验证准确率
            is_best (bool): 是否是最佳模型
        """
        checkpoint = {
            'epoch': epoch,
            'model_state_dict': self.model.state_dict(),
            'optimizer_state_dict': self.optimizer.state_dict(),
            'val_loss': val_loss,
            'val_acc': val_acc,
        }
        
        # 保存最新检查点
        checkpoint_path = os.path.join(
            self.config['checkpoint_dir'], 
            f'checkpoint_epoch_{epoch}.pth'
        )
        torch.save(checkpoint, checkpoint_path)
        
        # 保存最佳模型
        if is_best:
            best_path = os.path.join(
                self.config['checkpoint_dir'],
                'best_model.pth'
            )
            torch.save(checkpoint, best_path)
            self.logger.info(f'Saved best model with val_acc: {val_acc:.2f}%')
    
    def train(self):
        """执行完整的训练流程"""
        self.logger.info('Starting training...')
        self.logger.info(f'Device: {self.device}')
        self.logger.info(f'Model: {self.config["model"]["name"]}')
        
        for epoch in range(self.config['training']['epochs']):
            # 训练
            train_loss, train_acc = self.train_epoch(epoch)
            
            # 验证
            val_loss, val_acc = self.validate(epoch)
            
            # 调整学习率
            self.scheduler.step(val_loss)
            
            # 记录日志
            self.logger.info(
                f'Epoch {epoch+1}/{self.config["training"]["epochs"]} - '
                f'Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}%, '
                f'Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.2f}%'
            )
            
            # TensorBoard记录
            self.writer.add_scalar('Loss/train', train_loss, epoch)
            self.writer.add_scalar('Loss/val', val_loss, epoch)
            self.writer.add_scalar('Accuracy/train', train_acc, epoch)
            self.writer.add_scalar('Accuracy/val', val_acc, epoch)
            self.writer.add_scalar('Learning_Rate', 
                                 self.optimizer.param_groups[0]['lr'], epoch)
            
            # 保存检查点
            is_best = val_acc > self.best_val_acc
            if is_best:
                self.best_val_acc = val_acc
                self.best_val_loss = val_loss
            
            self.save_checkpoint(epoch, val_loss, val_acc, is_best)
        
        self.logger.info('Training completed!')
        self.logger.info(f'Best Val Acc: {self.best_val_acc:.2f}%')
        self.writer.close()


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='训练深度学习模型')
    parser.add_argument('--config', type=str, default='configs/default_config.yaml',
                       help='配置文件路径')
    args = parser.parse_args()
    
    # 加载配置
    with open(args.config, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    
    # 创建必要的目录
    os.makedirs(config['log_dir'], exist_ok=True)
    os.makedirs(config['checkpoint_dir'], exist_ok=True)
    
    # 开始训练
    trainer = Trainer(config)
    trainer.train()


if __name__ == '__main__':
    main()
