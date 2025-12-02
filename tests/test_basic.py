"""
简单的单元测试示例
"""

import sys
import pytest
from pathlib import Path

# 添加项目根目录到路径
sys.path.append(str(Path(__file__).parent.parent))


def test_import_modules():
    """测试能否正常导入模块"""
    try:
        from src.models.cnn_model import SimpleCNN
        from src.utils.metrics import calculate_accuracy
        from src.utils.logger import setup_logger
        assert True
    except ImportError as e:
        pytest.fail(f"Failed to import modules: {e}")


def test_model_creation():
    """测试模型创建"""
    try:
        import torch
        from src.models.cnn_model import SimpleCNN
        
        model = SimpleCNN(num_classes=10, input_channels=3)
        assert model is not None
        
        # 测试前向传播
        x = torch.randn(2, 3, 32, 32)
        output = model(x)
        assert output.shape == (2, 10)
    except ImportError:
        pytest.skip("PyTorch not installed")


if __name__ == '__main__':
    pytest.main([__file__])
