"""
数据加载和预处理模块
"""

import torch
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from PIL import Image
import os
import numpy as np


class CustomImageDataset(Dataset):
    """自定义图像数据集"""
    
    def __init__(self, data_dir, transform=None, split='train'):
        """
        初始化数据集
        
        Args:
            data_dir (str): 数据目录路径
            transform (callable, optional): 数据变换
            split (str): 数据集划分 ('train', 'val', 'test')
        """
        self.data_dir = data_dir
        self.transform = transform
        self.split = split
        self.images = []
        self.labels = []
        
        # 这里是示例代码，实际使用时需要根据具体数据集修改
        # self._load_data()
    
    def _load_data(self):
        """加载数据路径和标签"""
        # 示例实现
        pass
    
    def __len__(self):
        """返回数据集大小"""
        return len(self.images)
    
    def __getitem__(self, idx):
        """
        获取单个样本
        
        Args:
            idx (int): 样本索引
            
        Returns:
            tuple: (image, label)
        """
        img_path = self.images[idx]
        label = self.labels[idx]
        
        # 加载图像
        image = Image.open(img_path).convert('RGB')
        
        # 应用变换
        if self.transform:
            image = self.transform(image)
        
        return image, label


def get_transforms(input_size=32, augmentation=True):
    """
    获取数据变换
    
    Args:
        input_size (int): 输入图像大小
        augmentation (bool): 是否使用数据增强
        
    Returns:
        dict: 包含训练和验证变换的字典
    """
    if augmentation:
        train_transform = transforms.Compose([
            transforms.Resize((input_size, input_size)),
            transforms.RandomHorizontalFlip(),
            transforms.RandomRotation(10),
            transforms.ColorJitter(brightness=0.2, contrast=0.2, 
                                 saturation=0.2, hue=0.1),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406],
                               std=[0.229, 0.224, 0.225])
        ])
    else:
        train_transform = transforms.Compose([
            transforms.Resize((input_size, input_size)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406],
                               std=[0.229, 0.224, 0.225])
        ])
    
    val_transform = transforms.Compose([
        transforms.Resize((input_size, input_size)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                           std=[0.229, 0.224, 0.225])
    ])
    
    return {
        'train': train_transform,
        'val': val_transform
    }


def get_dataloaders(data_dir, batch_size=32, num_workers=4, 
                   input_size=32, augmentation=True):
    """
    获取数据加载器
    
    Args:
        data_dir (str): 数据目录
        batch_size (int): 批次大小
        num_workers (int): 工作进程数
        input_size (int): 输入图像大小
        augmentation (bool): 是否使用数据增强
        
    Returns:
        dict: 包含训练、验证和测试数据加载器的字典
    """
    transforms_dict = get_transforms(input_size, augmentation)
    
    # 创建数据集
    train_dataset = CustomImageDataset(
        data_dir, 
        transform=transforms_dict['train'],
        split='train'
    )
    
    val_dataset = CustomImageDataset(
        data_dir,
        transform=transforms_dict['val'],
        split='val'
    )
    
    test_dataset = CustomImageDataset(
        data_dir,
        transform=transforms_dict['val'],
        split='test'
    )
    
    # 创建数据加载器
    train_loader = DataLoader(
        train_dataset,
        batch_size=batch_size,
        shuffle=True,
        num_workers=num_workers,
        pin_memory=True
    )
    
    val_loader = DataLoader(
        val_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True
    )
    
    test_loader = DataLoader(
        test_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True
    )
    
    return {
        'train': train_loader,
        'val': val_loader,
        'test': test_loader
    }
