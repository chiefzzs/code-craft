import unittest
import os
import json
from unittest.mock import patch, MagicMock
from src.tools.main import process_root_request

class TestCodeGeneration(unittest.TestCase):
    
    def setUp(self):
        # 设置测试环境
        self.test_dir = os.path.join(os.path.dirname(__file__), 'test_output')
        os.makedirs(self.test_dir, exist_ok=True)
        
    def tearDown(self):
        # 取消清理测试环境，保留生成的文件以便检查
        pass
    
    @patch('src.tools.main.ToolFramework')
    def test_process_requirement_document(self, mock_tool_framework):
        """测试处理需求文档生成代码"""
        # 模拟ToolFramework的行为
        mock_instance = MagicMock()
        mock_instance.process_with_llm.return_value = {
            "status": "success",
            "result": {
                "generated_files": ["src/main.py", "src/config.py"]
            }
        }
        mock_tool_framework.return_value.__enter__.return_value = mock_instance
        
        # 调用被测函数
        user_input = "创建一个简单的Web应用，包含用户管理功能"
        result = process_root_request("requirement_document", user_input)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
    
    @patch('src.tools.main.ToolFramework')
    def test_process_design_document(self, mock_tool_framework):
        """测试处理设计文档生成代码"""
        # 模拟ToolFramework的行为
        mock_instance = MagicMock()
        mock_instance.process_with_llm.return_value = {
            "status": "success",
            "result": {
                "generated_files": ["src/controller/user_controller.py", "src/service/user_service.py"]
            }
        }
        mock_tool_framework.return_value.__enter__.return_value = mock_instance
        
        # 调用被测函数
        user_input = "设计用户管理模块的架构，包含控制器、服务层和数据访问层"
        result = process_root_request("design_document", user_input)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
    
    @patch('src.tools.main.ToolFramework')
    def test_process_testcases_document(self, mock_tool_framework):
        """测试处理测试用例文档生成代码"""
        # 模拟ToolFramework的行为
        mock_instance = MagicMock()
        mock_instance.process_with_llm.return_value = {
            "status": "success",
            "result": {
                "generated_test_files": ["test/test_user_service.py"]
            }
        }
        mock_tool_framework.return_value.__enter__.return_value = mock_instance
        
        # 调用被测函数
        user_input = "为用户服务模块编写测试用例，覆盖创建、查询、更新和删除功能"
        result = process_root_request("testcases_document", user_input)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
    
    @patch('src.tools.main.ToolFramework')
    def test_process_codes_document(self, mock_tool_framework):
        """测试处理代码文档生成代码文件列表"""
        # 模拟ToolFramework的行为
        mock_instance = MagicMock()
        mock_instance.process_with_llm.return_value = {
            "status": "success",
            "result": {
                "tasks": [
                    {
                        "file_name": "main.py",
                        "function_desc": "应用程序主入口",
                        "module_level": ["src"]
                    },
                    {
                        "file_name": "user_service.py",
                        "function_desc": "用户服务实现",
                        "module_level": ["src", "service"]
                    }
                ]
            }
        }
        mock_tool_framework.return_value.__enter__.return_value = mock_instance
        
        # 调用被测函数
        user_input = "根据设计生成核心代码文件"
        result = process_root_request("codes_document", user_input)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
    
    @patch('src.tools.main.ToolFramework')
    def test_process_code_document(self, mock_tool_framework):
        """测试处理单个代码文件生成"""
        # 模拟ToolFramework的行为
        mock_instance = MagicMock()
        mock_instance.process_with_llm.return_value = {
            "status": "success",
            "result": {
                "file_path": "src/service/user_service.py",
                "content": "# 用户服务实现代码"
            }
        }
        mock_tool_framework.return_value.__enter__.return_value = mock_instance
        
        # 调用被测函数
        user_input = "生成用户服务模块的实现代码"
        result = process_root_request("code_document", user_input)
        
        # 验证结果
        self.assertEqual(result["status"], "success")
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()

if __name__ == '__main__':
    unittest.main()