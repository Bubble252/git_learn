"""
评估指标计算
"""

import torch
import numpy as np
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix


def calculate_accuracy(outputs, targets):
    """
    计算准确率
    
    Args:
        outputs (torch.Tensor): 模型输出
        targets (torch.Tensor): 真实标签
        
    Returns:
        float: 准确率
    """
    _, predicted = torch.max(outputs, 1)
    correct = (predicted == targets).sum().item()
    total = targets.size(0)
    return 100.0 * correct / total


def calculate_metrics(y_true, y_pred, average='macro'):
    """
    计算多个评估指标
    
    Args:
        y_true (array-like): 真实标签
        y_pred (array-like): 预测标签
        average (str): 平均方式 ('micro', 'macro', 'weighted')
        
    Returns:
        dict: 包含各种指标的字典
    """
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, average=average, zero_division=0
    )
    
    accuracy = accuracy_score(y_true, y_pred)
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1
    }


def get_confusion_matrix(y_true, y_pred):
    """
    计算混淆矩阵
    
    Args:
        y_true (array-like): 真实标签
        y_pred (array-like): 预测标签
        
    Returns:
        numpy.ndarray: 混淆矩阵
    """
    return confusion_matrix(y_true, y_pred)
