import os
import sys
import unittest
import shutil

# 添加项目根目录到Python路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from src.local_tools.projectManager import ProjectManager


class TestProjectManager(unittest.TestCase):
    def setUp(self):
        # 创建测试临时目录
        self.test_output_dir = "test_output"
        if os.path.exists(self.test_output_dir):
            shutil.rmtree(self.test_output_dir)
        
    def tearDown(self):
        # 取消清理测试目录，保留生成的文件以便检查
        # if os.path.exists(self.test_output_dir):
        #     shutil.rmtree(self.test_output_dir)
    
    def test_init_default_path(self):
        """测试默认初始化路径"""
        manager = ProjectManager()
        self.assertEqual(manager.output_path, "output/ex1")
    
    def test_init_custom_path(self):
        """测试自定义初始化路径"""
        custom_path = "custom/output/path"
        manager = ProjectManager(custom_path)
        self.assertEqual(manager.output_path, custom_path)
    
    def test_set_output_path(self):
        """测试设置输出路径方法"""
        manager = ProjectManager()
        new_path = "new/output/path"
        manager.set_output_path(new_path)
        self.assertEqual(manager.output_path, new_path)
    
    def test_generate_file_overwrite(self):
        """测试覆盖模式生成文件"""
        manager = ProjectManager(self.test_output_dir)
        file_path = "test/file.txt"
        content = "测试内容"
        
        # 生成文件
        full_path = manager.generate_file(file_path, content)
        expected_path = os.path.join(self.test_output_dir, file_path)
        
        # 验证文件是否生成
        self.assertTrue(os.path.exists(expected_path))
        self.assertEqual(full_path, expected_path)
        
        # 验证文件内容
        with open(expected_path, 'r', encoding='utf-8') as f:
            self.assertEqual(f.read(), content)
        
        # 测试覆盖
        new_content = "新的测试内容"
        manager.generate_file(file_path, new_content)
        with open(expected_path, 'r', encoding='utf-8') as f:
            self.assertEqual(f.read(), new_content)
    
    def test_generate_file_append(self):
        """测试追加模式生成文件"""
        manager = ProjectManager(self.test_output_dir)
        file_path = "test/log.txt"
        content1 = "第一条日志\n"
        content2 = "第二条日志\n"
        
        # 先使用覆盖模式创建文件
        manager.generate_file(file_path, content1)
        expected_path = os.path.join(self.test_output_dir, file_path)
        
        # 然后追加内容
        manager.generate_file(file_path, content2, mode='append')
        
        # 验证内容是否正确追加
        with open(expected_path, 'r', encoding='utf-8') as f:
            self.assertEqual(f.read(), content1 + content2)
    
    def test_create_directories(self):
        """测试自动创建目录结构"""
        manager = ProjectManager(self.test_output_dir)
        nested_path = "level1/level2/level3/file.txt"
        content = "测试内容"
        
        # 生成文件
        full_path = manager.generate_file(nested_path, content)
        expected_path = os.path.join(self.test_output_dir, nested_path)
        
        # 验证目录和文件是否创建
        self.assertTrue(os.path.exists(expected_path))
        self.assertTrue(os.path.exists(os.path.join(self.test_output_dir, "level1")))
        self.assertTrue(os.path.exists(os.path.join(self.test_output_dir, "level1/level2")))
        self.assertTrue(os.path.exists(os.path.join(self.test_output_dir, "level1/level2/level3")))


if __name__ == '__main__':
    unittest.main()