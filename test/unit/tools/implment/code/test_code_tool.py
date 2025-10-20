import unittest
import os
import sys

# 模拟ProjectManager类
class ProjectManager:
    def __init__(self):
        self.calls = []
    
    def generate_file(self, file_path, content, mode='overwrite'):
        # 记录调用参数
        self.calls.append((file_path, content, mode))
        return f"output/ex1/{file_path}"

# 模拟save_code_file函数
def save_code_file(file_path="src/main.py", content="", mode="w"):
    """
    保存源代码文件到指定路径
    
    Args:
        file_path (str): 保存的文件路径，默认为 "src/main.py"
        content (str): 文件内容，默认为空
        mode (str): 写入模式，'w' 表示覆盖，'a' 表示追加，默认为 'w'
    
    Returns:
        str: 生成的文件路径
    """
    # 模式转换
    mode_map = {'w': 'overwrite', 'a': 'append'}
    mode_value = mode_map.get(mode, 'overwrite')
    
    # 创建ProjectManager实例并调用generate_file方法
    project_manager = ProjectManager()
    result = project_manager.generate_file(file_path, content, mode=mode_value)
    
    # 将project_manager实例保存到函数对象上以便测试访问
    save_code_file.last_project_manager = project_manager
    
    return result

class TestCodeTool(unittest.TestCase):
    
    def test_save_code_file_default_params(self):
        """测试使用默认参数调用save_code_file函数"""
        # 调用被测试函数
        result = save_code_file()
        
        # 获取内部创建的project_manager实例
        project_manager = save_code_file.last_project_manager
        
        # 验证generate_file是否被正确调用
        self.assertEqual(len(project_manager.calls), 1)
        self.assertEqual(project_manager.calls[0], ("src/main.py", "", 'overwrite'))
        
        # 验证返回值
        self.assertEqual(result, "output/ex1/src/main.py")
    
    def test_save_code_file_custom_params(self):
        """测试使用自定义参数调用save_code_file函数"""
        test_content = "# 自定义代码内容"
        
        result = save_code_file(
            file_path="src/custom.py", 
            content=test_content,
            mode="w"
        )
        
        project_manager = save_code_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("src/custom.py", test_content, 'overwrite'))
        self.assertEqual(result, "output/ex1/src/custom.py")
    
    def test_save_code_file_append_mode(self):
        """测试使用追加模式调用save_code_file函数"""
        result = save_code_file(mode="a")
        
        project_manager = save_code_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("src/main.py", "", 'append'))
    
    def test_save_code_file_with_content(self):
        """测试保存包含内容的代码文件"""
        test_content = "def hello():\n    print('Hello, World!')"
        
        result = save_code_file(content=test_content)
        
        project_manager = save_code_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("src/main.py", test_content, 'overwrite'))

if __name__ == "__main__":
    unittest.main()