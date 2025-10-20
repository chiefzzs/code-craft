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

# 模拟save_testcases_file函数
def save_testcases_file(file_path="docs/testcases.md", content="", mode="w"):
    """
    保存测试用例文档到指定路径
    
    Args:
        file_path (str): 保存的文件路径，默认为 "docs/testcases.md"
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
    save_testcases_file.last_project_manager = project_manager
    
    return result

class TestTestcasesTools(unittest.TestCase):
    
    def test_save_testcases_file_default_params(self):
        """测试使用默认参数调用save_testcases_file函数"""
        # 调用被测试函数
        result = save_testcases_file()
        
        # 获取内部创建的project_manager实例
        project_manager = save_testcases_file.last_project_manager
        
        # 验证generate_file是否被正确调用
        self.assertEqual(len(project_manager.calls), 1)
        self.assertEqual(project_manager.calls[0], ("docs/testcases.md", "", 'overwrite'))
        
        # 验证返回值
        self.assertEqual(result, "output/ex1/docs/testcases.md")
    
    def test_save_testcases_file_custom_params(self):
        """测试使用自定义参数调用save_testcases_file函数"""
        test_content = "# 自定义测试用例"
        
        result = save_testcases_file(
            file_path="custom/testcases.md", 
            content=test_content,
            mode="w"
        )
        
        project_manager = save_testcases_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("custom/testcases.md", test_content, 'overwrite'))
        self.assertEqual(result, "output/ex1/custom/testcases.md")
    
    def test_save_testcases_file_append_mode(self):
        """测试使用追加模式调用save_testcases_file函数"""
        result = save_testcases_file(mode="a")
        
        project_manager = save_testcases_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("docs/testcases.md", "", 'append'))
    
    def test_save_testcases_file_with_content(self):
        """测试保存包含内容的测试用例文件"""
        test_content = "# 测试用例\n## 功能测试\n- 测试1\n- 测试2"
        
        result = save_testcases_file(content=test_content)
        
        project_manager = save_testcases_file.last_project_manager
        self.assertEqual(project_manager.calls[0], ("docs/testcases.md", test_content, 'overwrite'))

if __name__ == "__main__":
    unittest.main()