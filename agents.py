import os
from openai import OpenAI
from anthropic import Anthropic
from config import DEFAULT_MODEL, DEFAULT_PROVIDER, OPENAI_API_KEY, ANTHROPIC_API_KEY

def get_llm_client(provider: str = DEFAULT_PROVIDER):
    """获取LLM客户端"""
    if provider == "openai":
        if not OPENAI_API_KEY:
            raise ValueError("请设置 OPENAI_API_KEY 环境变量")
        return OpenAI(api_key=OPENAI_API_KEY)
    elif provider == "anthropic":
        if not ANTHROPIC_API_KEY:
            raise ValueError("请设置 ANTHROPIC_API_KEY 环境变量")
        return Anthropic(api_key=ANTHROPIC_API_KEY)
    else:
        raise ValueError(f"不支持的 provider: {provider}，仅支持 openai 和 anthropic")

class AnalysisAgent:
    """代码分析Agent，负责分析代码结构和逻辑"""
    def __init__(self, model: str = DEFAULT_MODEL, provider: str = DEFAULT_PROVIDER):
        self.model = model
        self.provider = provider
        self.client = get_llm_client(provider)
    
    def analyze(self, code: str) -> str:
        """分析代码，返回结构化的分析报告"""
        prompt = f"""
        你是一名专业的代码分析师，请分析以下Python代码，输出详细的分析报告：
        1. 模块的整体功能
        2. 每个函数/类的功能、参数、返回值
        3. 代码中的关键逻辑和业务流程
        4. 可能的边界情况和注意事项
        
        代码内容：
        ```python
        {code}
        ```
        
        请输出清晰的分析报告，不要添加代码，只输出分析内容。
        """
        
        if self.provider == "openai":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            return response.choices[0].message.content
        elif self.provider == "anthropic":
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text

class CommentAgent:
    """代码注释Agent，负责根据分析结果为代码添加规范的中文注释"""
    def __init__(self, model: str = DEFAULT_MODEL, provider: str = DEFAULT_PROVIDER):
        self.model = model
        self.provider = provider
        self.client = get_llm_client(provider)
    
    def add_comments(self, code: str, analysis: str) -> str:
        """根据分析结果，为代码添加详细的中文注释"""
        prompt = f"""
        你是一名专业的代码注释专家，请根据以下代码和分析报告，为代码添加详细、规范的中文注释。
        要求：
        1. 为模块添加文件级docstring，说明模块整体功能
        2. 为每个函数/类添加标准的docstring，包含功能、参数、返回值说明
        3. 为复杂的逻辑行添加行内注释，解释为什么这么做
        4. 不要修改代码的逻辑和结构，只添加注释
        5. 注释要清晰易懂，符合Python的PEP 8规范
        6. 只输出完整的、带注释的代码，不要添加其他内容
        
        分析报告：
        {analysis}
        
        原始代码：
        ```python
        {code}
        ```
        
        请输出完整的带注释的代码：
        """
        
        if self.provider == "openai":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            result = response.choices[0].message.content
        elif self.provider == "anthropic":
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=[{"role": "user", "content": prompt}]
            )
            result = response.content[0].text
        
        # 去掉可能的markdown代码块标记
        if result.startswith("```python"):
            result = result[len("```python"):].strip()
        if result.endswith("```"):
            result = result[:-3].strip()
        
        return result
