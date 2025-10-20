import unittest
import os
import json
from unittest.mock import patch, MagicMock
from src.tools.main import process_root_request
from src.tools.implment.code.testcases_tool import generate_test_codes_from_tasks, save_test_code_file

class TestTestCodeGeneration(unittest.TestCase):
    
    def setUp(self):
        # 设置测试环境
        self.test_dir = os.path.join(os.path.dirname(__file__), 'test_test_output')
        os.makedirs(self.test_dir, exist_ok=True)
        
    def tearDown(self):
        # 取消清理测试环境，保留生成的文件以便检查
        pass
    
    @patch('src.tools.main.ToolFramework')
    def test_process_testcases_code_document(self, mock_tool_framework):
        """测试处理测试用例代码文档生成测试任务列表"""
        # 模拟ToolFramework的行为
        mock_instance = MagicMock()
        mock_instance.process_with_llm.return_value = {
            "status": "success",
            "result": {
                "tasks": [
                    {
                        "file_name": "test_user_service.py",
                        "function_desc": "测试用户服务层的业务逻辑",
                        "module_level": ["test", "service", "user"]
                    },
                    {
                        "file_name": "test_product_controller.py",
                        "function_desc": "测试产品控制器的HTTP请求处理",
                        "module_level": ["test", "controller", "product"]
                    }
                ]
            }
        }
        mock_tool_framework.return_value.__enter__.return_value = mock_instance
        
        # 调用被测函数
        user_input = "为项目生成所有必要的测试代码"
        result = process_root_request("testcases_code_document", user_input)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
    
    @patch('src.tools.main.ToolFramework')
    def test_process_testcase_document(self, mock_tool_framework):
        """测试处理单个测试文件生成"""
        # 模拟ToolFramework的行为
        mock_instance = MagicMock()
        mock_instance.process_with_llm.return_value = {
            "status": "success",
            "result": {
                "file_path": "test/service/user/test_user_service.py",
                "content": "# 用户服务测试代码"
            }
        }
        mock_tool_framework.return_value.__enter__.return_value = mock_instance
        
        # 调用被测函数
        user_input = "生成用户服务模块的单元测试代码"
        result = process_root_request("testcase_document", user_input)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
    
    @patch('src.tools.implment.code.testcases_tool.process_root_request')
    def test_generate_test_codes_from_tasks(self, mock_process_root_request):
        """测试generate_test_codes_from_tasks函数递归调用process_root_request"""
        # 模拟process_root_request的行为
        mock_process_root_request.return_value = {
            "status": "success",
            "result": {
                "file_path": "test/service/user/test_user_service.py",
                "content": "# 用户服务测试代码"
            }
        }
        
        # 准备测试任务
        tasks = [
            {
                "file_name": "test_user_service.py",
                "function_desc": "测试用户服务",
                "module_level": ["service", "user"]
            }
        ]
        
        # 调用被测函数
        result = generate_test_codes_from_tasks(tasks=tasks)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        self.assertEqual(len(result["results"]), 1)
        mock_process_root_request.assert_called_once_with(
            "testcase_document",
            "测试文件名: test_user_service.py\n模块路径: service/user\n测试功能: 测试用户服务"
        )
    
    @patch('src.local_tools.projectManager.ProjectManager.save_file')
    def test_save_test_code_file(self, mock_save_file):
        """测试save_test_code_file函数保存测试文件"""
        # 模拟ProjectManager.save_file的行为
        mock_save_file.return_value = True
        
        # 调用被测函数
        file_path = "test/service/user/test_user_service.py"
        content = "# 测试代码内容"
        result = save_test_code_file(file_path=file_path, content=content)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        mock_save_file.assert_called_once_with(file_path, content)
    
    @patch('src.tools.implment.code.testcases_tool.process_root_request')
    def test_generate_test_codes_from_tasks_multiple_tasks(self, mock_process_root_request):
        """测试generate_test_codes_from_tasks处理多个任务"""
        # 模拟process_root_request的行为
        mock_process_root_request.side_effect = [
            {
                "status": "success",
                "result": {"file_path": "test/service/user/test_user_service.py", "content": "# 测试代码1"}
            },
            {
                "status": "success",
                "result": {"file_path": "test/controller/product/test_product_controller.py", "content": "# 测试代码2"}
            }
        ]
        
        # 准备测试任务
        tasks = [
            {
                "file_name": "test_user_service.py",
                "function_desc": "测试用户服务",
                "module_level": ["service", "user"]
            },
            {
                "file_name": "test_product_controller.py",
                "function_desc": "测试产品控制器",
                "module_level": ["controller", "product"]
            }
        ]
        
        # 调用被测函数
        result = generate_test_codes_from_tasks(tasks=tasks)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        self.assertEqual(len(result["results"]), 2)
        self.assertEqual(mock_process_root_request.call_count, 2)

if __name__ == '__main__':
    unittest.main()