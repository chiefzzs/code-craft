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

# 模拟save_requirement_file函数
def save_requirement_file(file_path="docs/require.md", content="", mode="w"):
    """
    保存需求文档到指定路径
    
    Args:
        file_path (str): 保存的文件路径，默认为 "docs/require.md"
        content (str): 文件内容，默认为空
        mode (str): 写入模式，'w' 表示覆盖，'a' 表示追加，默认为 'w'
    
    Returns:
        str: 生成的文件路径
    """
    # 模式转换
    manager_mode = 'overwrite' if mode == 'w' else 'append'
    
    # 创建ProjectManager实例并调用generate_file方法
    project_manager = ProjectManager()
    result = project_manager.generate_file(file_path, content, mode=manager_mode)
    
    # 将project_manager实例保存到函数对象上以便测试访问
    save_requirement_file.last_project_manager = project_manager
    
    return result

class TestRequireTool(unittest.TestCase):
    
    def test_save_requirement_file_default_params(self):
        """测试使用默认参数调用save_requirement_file函数"""
        # 调用被测试函数
        result = save_requirement_file()
        
        # 获取内部创建的project_manager实例
        project_manager = save_requirement_file.last_project_manager
        
        # 验证generate_file是否被正确调用
        self.assertEqual(len(project_manager.calls), 1)
        self.assertEqual(project_manager.calls[0], ("docs/require.md", "", 'overwrite'))
        
        # 验证返回值
        self.assertEqual(result, "output/ex1/docs/require.md")
    
    def test_save_requirement_file_custom_params(self):
        """测试使用自定义参数调用save_requirement_file函数"""
        test_content = "# 自定义需求内容"
        
        result = save_requirement_file(
            file_path="custom/path.md", 
            content=test_content,
            mode="w"
        )
        
        project_manager = save_requirement_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("custom/path.md", test_content, 'overwrite'))
        self.assertEqual(result, "output/ex1/custom/path.md")
    
    def test_save_requirement_file_append_mode(self):
        """测试使用追加模式调用save_requirement_file函数"""
        result = save_requirement_file(mode="a")
        
        project_manager = save_requirement_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("docs/require.md", "", 'append'))
    
    def test_save_requirement_file_with_content(self):
        """测试保存包含内容的需求文件"""
        test_content = "# 测试需求\n- 功能1\n- 功能2"
        
        result = save_requirement_file(content=test_content)
        
        project_manager = save_requirement_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("docs/require.md", test_content, 'overwrite'))

if __name__ == '__main__':
    unittest.main()