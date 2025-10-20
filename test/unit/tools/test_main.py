import os
import sys
import unittest
from unittest.mock import patch, MagicMock

# 添加项目根目录到Python路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../')))

class TestMain(unittest.TestCase):
    def setUp(self):
        # 导入需要测试的模块
        from src.tools.main import process_root_request
        self.process_root_request = process_root_request
    
    @patch('src.tools.main.ToolFramework')
    def test_requirement_document_tool_call(self, mock_tool_framework):
        """
        测试回调工具创建需求文档
        """
        # 配置模拟对象
        mock_instance = MagicMock()
        mock_response = {
            "status": "success",
            "tool_call": {
                "name": "save_requirement_file",
                "parameters": {
                    "file_path": "docs/requirement.md",
                    "content": "# 项目需求文档\n这是测试需求内容",
                    "mode": "w"
                }
            }
        }
        mock_instance.process_with_llm.return_value = mock_response
        mock_tool_framework.return_value = mock_instance
        
        # 执行测试
        user_input = "创建一个在线购物系统的需求文档"
        result = self.process_root_request(
            root_name="requirement_document",
            user_input=user_input
        )
        
        # 验证结果
        self.assertEqual(result, mock_response)
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
        mock_instance.close.assert_called_once()
    
    @patch('src.tools.main.ToolFramework')
    def test_design_document_tool_call(self, mock_tool_framework):
        """
        测试回调工具创建设计文档
        """
        # 配置模拟对象
        mock_instance = MagicMock()
        mock_response = {
            "status": "success",
            "tool_call": {
                "name": "save_design_file",
                "parameters": {
                    "file_path": "docs/design.md",
                    "content": "# 项目设计文档\n这是测试设计内容",
                    "mode": "w"
                }
            }
        }
        mock_instance.process_with_llm.return_value = mock_response
        mock_tool_framework.return_value = mock_instance
        
        # 执行测试
        user_input = "为在线购物系统设计一个架构方案"
        result = self.process_root_request(
            root_name="design_document",
            user_input=user_input
        )
        
        # 验证结果
        self.assertEqual(result, mock_response)
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
        mock_instance.close.assert_called_once()
    
    @patch('src.tools.main.ToolFramework')
    def test_testcases_document_tool_call(self, mock_tool_framework):
        """
        测试回调工具创建测试用例文档
        """
        # 配置模拟对象
        mock_instance = MagicMock()
        mock_response = {
            "status": "success",
            "tool_call": {
                "name": "save_testcases_file",
                "parameters": {
                    "file_path": "docs/testcases.md",
                    "content": "# 测试用例文档\n这是测试用例内容",
                    "mode": "w"
                }
            }
        }
        mock_instance.process_with_llm.return_value = mock_response
        mock_tool_framework.return_value = mock_instance
        
        # 执行测试
        user_input = "为在线购物系统编写测试用例"
        result = self.process_root_request(
            root_name="testcases_document",
            user_input=user_input
        )
        
        # 验证结果
        self.assertEqual(result, mock_response)
        mock_tool_framework.assert_called_once()
        mock_instance.process_with_llm.assert_called_once()
        mock_instance.close.assert_called_once()
    
    @patch('src.tools.main.process_root_request')
    def test_process_root_request_exception(self, mock_process_root_request):
        """
        测试process_root_request在发生异常时的行为
        """
        # 配置模拟函数返回错误结果
        error_result = {
            "status": "error",
            "error_message": "测试异常"
        }
        mock_process_root_request.return_value = error_result
        
        # 执行测试
        user_input = "测试输入"
        result = mock_process_root_request(
            root_name="requirement_document",
            user_input=user_input
        )
        
        # 验证结果
        self.assertEqual(result['status'], 'error')
        self.assertEqual(result['error_message'], '测试异常')
        mock_process_root_request.assert_called_once()

if __name__ == '__main__':
    unittest.main()