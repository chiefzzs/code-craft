# 项目设计文档

## 1. 系统架构

### 1.1 架构概述
本系统采用分层架构设计，主要包括用户交互层、业务逻辑层、工具实现层和基础设施层。系统以ToolFramework为核心，通过配置驱动的方式管理各种文档和代码生成工具。整体架构实现了高内聚、低耦合的设计理念，便于扩展和维护。

### 1.2 技术栈
- **前端**：无（命令行工具）
- **后端**：Python 3.8+
- **框架**：无（自定义框架）
- **数据库**：无（文件存储）
- **中间件**：无
- **基础设施**：
  - 外部LLM服务
  - 文件系统

### 1.3 架构图
```
+-------------------+
|   用户交互层       |
|   (命令行工具)     |
+-------------------+
         |
+-------------------+
|   业务逻辑层       |
|   (ToolFramework)  |
+-------------------+
         |
+-------------------+
|   工具实现层       |
|   (各种生成工具)    |
+-------------------+
         |
+-------------------+
|   基础设施层       |
|   (LLM + 文件系统)  |
+-------------------+
```

## 2. 模块划分

### 2.1 模块列表
1. **ToolFramework**：核心框架，负责配置管理、工具调度和LLM交互
2. **LLM客户端**：负责与外部大语言模型服务通信
3. **文档生成工具**：包括需求文档、设计文档和测试用例文档生成
4. **代码生成工具**：包括源代码和测试代码生成
5. **项目管理器**：负责项目文件和目录结构管理

### 2.2 模块详细设计

#### 2.2.1 ToolFramework模块
- **功能描述**：作为系统的核心框架，负责加载配置、初始化LLM客户端、处理用户请求并调度相应的工具
- **关键类/函数**：
  - `__init__`: 初始化框架，设置配置文件路径
  - `load_config`: 加载并解析配置文件
  - `get_root_config`: 获取指定根节点的配置信息
  - `get_tools_by_names`: 根据名称获取工具配置
  - `process_with_llm`: 处理用户输入，调用LLM并执行工具回调
  - `initialize_llm_client`: 初始化LLM客户端
- **流程图**：
  ```
  用户请求 → load_config → get_root_config → initialize_llm_client → 
  call_with_tools → tool_dispatch → execute_tool → return_result
  ```

#### 2.2.2 LLM客户端模块
- **功能描述**：封装与外部大语言模型服务的交互逻辑，提供统一的调用接口
- **关键类/函数**：
  - `create_llm_client`: 创建LLM客户端实例
  - `call_with_tools`: 调用LLM并支持工具使用
  - `close`: 关闭客户端连接

#### 2.2.3 文档生成工具模块
- **功能描述**：负责生成各类项目文档，包括需求文档、设计文档和测试用例文档
- **关键类/函数**：
  - `save_requirement_file`: 保存需求文档
  - `save_design_file`: 保存设计文档
  - `save_testcases_file`: 保存测试用例文档

#### 2.2.4 代码生成工具模块
- **功能描述**：负责生成项目所需的源代码和测试代码
- **关键类/函数**：
  - `save_code_file`: 保存源代码文件
  - `save_test_code_file`: 保存测试代码文件
  - `generate_codes_from_tasks`: 从任务列表生成多个代码文件
  - `generate_test_codes_from_tasks`: 从任务列表生成多个测试代码文件

#### 2.2.5 项目管理器模块
- **功能描述**：管理项目的文件和目录结构，提供文件操作接口
- **关键类/函数**：
  - 项目目录创建和管理
  - 文件读写操作
  - 路径解析和规范化

## 3. API设计

### 3.1 函数API设计

#### 3.1.1 process_root_request
```python
def process_root_request(root_name: str, user_input: str, config_path: str = None, model_config: dict = None) -> Dict[str, Any]:
    """
    处理根节点请求的便捷函数
    
    Args:
        root_name: 配置文件根节点名字
        user_input: 用户输入的信息
        config_path: 配置文件路径（可选）
        model_config: 模型配置参数（可选）
        
    Returns:
        dict: 处理结果，包含status、tool_call等信息
    """
```

#### 3.1.2 ToolFramework类API
```python
class ToolFramework:
    def __init__(self, config_path: str = None):
        """初始化工具框架"""
        
    def load_config(self):
        """加载配置文件"""
        
    def get_root_config(self, root_name: str) -> Optional[Dict[str, Any]]:
        """获取指定名称的根节点配置"""
        
    def get_tools_by_names(self, tool_names: list) -> list:
        """根据工具名称列表获取工具配置"""
        
    def process_with_llm(self, root_name: str, user_input: str, model_config: dict = None) -> Dict[str, Any]:
        """处理用户输入，调用大模型并执行工具回调"""
        
    def initialize_llm_client(self, model_config: dict = None):
        """初始化LLM客户端"""
        
    def close(self):
        """关闭框架资源"""
```

### 3.2 工具函数API

#### 3.2.1 文档工具API
```python
def save_requirement_file(file_path: str = "docs/require.md", content: str, mode: str = "w"):
    """保存需求文档到指定路径"""
    

def save_design_file(file_path: str = "docs/design.md", content: str, mode: str = "w"):
    """保存设计文档到指定路径"""
    

def save_testcases_file(file_path: str = "docs/testcases.md", content: str, mode: str = "w"):
    """保存测试用例文档到指定路径"""
```

#### 3.2.2 代码工具API
```python
def save_code_file(file_path: str, content: str, mode: str = "w"):
    """保存代码文件到指定路径"""
    

def save_test_code_file(file_path: str, content: str, mode: str = "w"):
    """保存测试代码文件到指定路径"""
    

def generate_codes_from_tasks(tasks: list):
    """从任务列表生成多个代码文件"""
    

def generate_test_codes_from_tasks(tasks: list):
    """从任务列表生成多个测试代码文件"""
```

## 4. 数据库设计

本系统不使用传统数据库，采用文件系统存储以下内容：

1. **配置文件**：JSON格式，存储工具定义和根节点配置
2. **模板文件**：文本格式，存储文档和代码生成模板
3. **生成文件**：Markdown和源代码文件，存储生成的文档和代码

## 5. 关键算法与实现

### 5.1 配置解析算法
- **描述**：解析JSON格式的配置文件，提取工具定义和根节点配置
- **时间复杂度**：O(n)，其中n为配置文件的大小
- **空间复杂度**：O(n)
- **实现方式**：使用Python的json库进行解析，然后构建配置对象

### 5.2 工具调度算法
- **描述**：根据LLM返回的工具调用信息，动态导入并执行对应的工具函数
- **时间复杂度**：O(1)，工具查找和调用为常数时间
- **空间复杂度**：O(1)
- **实现方式**：使用条件判断和动态导入机制

### 5.3 模板加载与渲染
- **描述**：加载预定义模板，结合用户输入生成最终内容
- **时间复杂度**：O(n)，其中n为模板大小
- **空间复杂度**：O(n)
- **实现方式**：文件读取和字符串处理

## 6. 安全性设计

### 6.1 输入验证
- 对用户输入进行严格的格式和内容验证
- 限制文件路径操作，防止路径遍历攻击
- 对生成的代码进行安全检查

### 6.2 权限控制
- 限制文件写入权限，仅允许写入指定目录
- 对敏感操作进行权限验证

### 6.3 数据安全
- 避免在日志中记录敏感信息
- 对临时文件进行安全处理

## 7. 性能优化

### 7.1 缓存机制
- 对频繁访问的配置和模板进行缓存
- 缓存LLM客户端实例以减少连接建立开销

### 7.2 异步处理
- 对耗时操作考虑使用异步处理方式
- 支持并发文件操作

### 7.3 资源管理
- 及时释放不再使用的资源
- 合理管理内存使用，避免内存泄漏