# Agent Code Commenter

一个基于多Agent协作的智能代码注释工具，通过两个专业Agent的协作，自动为Python代码添加详细、规范的中文注释。

## 功能特点

- 🤖 **多Agent协作**：分析Agent负责理解代码逻辑，注释Agent负责生成规范注释
- 🔍 **深度代码分析**：自动识别模块、函数、类的结构和业务逻辑
- 📝 **规范注释生成**：生成符合PEP 8规范的中文注释，包含文件级、函数级、行内注释
- 🔧 **灵活的LLM支持**：支持OpenAI GPT和Anthropic Claude两种主流大模型
- ⚡ **简单易用**：一行命令即可完成代码注释，无需复杂配置

## 项目结构

```
agent-code-commenter/
├── main.py              # 主程序入口
├── agents.py            # Agent实现：分析Agent和注释Agent
├── config.py            # 配置文件
├── requirements.txt     # 依赖列表
├── .gitignore           # Git忽略文件
├── .env                 # 环境变量配置（本地使用，不上传GitHub）
└── example/
    └── sample.py        # 示例代码文件
```

## 安装与使用

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置API密钥

在项目根目录创建`.env`文件，填入你的API密钥：

```env
# 使用OpenAI的话配置这个
OPENAI_API_KEY=sk-你的OpenAI密钥

# 使用Anthropic的话配置这个
# ANTHROPIC_API_KEY=sk-ant-你的Anthropic密钥
```

### 3. 运行工具

```bash
python main.py 你的代码文件路径
```

例如处理示例文件：
```bash
python main.py example/sample.py
```

### 切换到Claude模型

修改`config.py`中的配置：
```python
DEFAULT_MODEL = "claude-3-5-sonnet-20241022"
DEFAULT_PROVIDER = "anthropic"
```

然后确保`.env`中配置了`ANTHROPIC_API_KEY`即可。

## 工作流程

1. **文件读取**：读取目标代码文件的内容
2. **代码分析**：分析Agent读取代码，生成详细的结构和逻辑分析报告
3. **注释生成**：注释Agent根据分析报告，为代码添加规范的中文注释
4. **文件保存**：将带注释的代码写回原文件

## 示例效果

### 原始代码
```python
def calculate_discount(price, customer_type, years):
    if customer_type == "vip":
        base_discount = 0.2
    else:
        base_discount = 0.1
    loyalty_bonus = min(years * 0.01, 0.15)
    final_price = price * (1 - base_discount - loyalty_bonus)
    return final_price
```

### 处理后代码
```python
"""
价格折扣计算模块
提供基于客户类型和忠诚度的智能折扣计算功能，用于计算商品的最终售价。
"""

def calculate_discount(
    price: float,
    customer_type: str,
    years: int
) -> float:
    """计算客户的最终折扣价格。
    根据客户类型和购买年限，综合计算折扣比例，得到商品的最终售价。
    
    Args:
        price: 商品的原始价格
        customer_type: 客户类型，支持"vip"和普通客户
        years: 客户的购买年限，用于计算忠诚度奖励折扣
    
    Returns:
        应用所有折扣后的最终价格
    """
    # VIP客户享受更高的基础折扣比例
    if customer_type == "vip":
        base_discount = 0.2
    else:
        base_discount = 0.1
    
    # 忠诚度奖励：每购买一年增加1%折扣，最高不超过15%
    loyalty_bonus = min(years * 0.01, 0.15)
    
    # 计算最终价格：原始价格扣除基础折扣和忠诚度奖励
    final_price = price * (1 - base_discount - loyalty_bonus)
    return final_price
```

## 部署到GitHub

如果你想要将这个项目部署到GitHub，可以按照以下步骤操作：

1. 在GitHub上创建一个名为`agent-code-commenter`的公开仓库
2. 在本地项目目录初始化Git：
   ```bash
   git init
   git add .
   git commit -m "feat: 多Agent代码注释工具初始版本"
   git remote add origin https://github.com/你的用户名/agent-code-commenter.git
   git push -u origin main
   ```
3. 确保`.env`文件已经被`.gitignore`忽略，不会上传到GitHub

## 常见问题

- **权限不足**：如果`git push`提示权限不足，请使用GitHub Personal Access Token作为密码
- **模块找不到**：请确保已经执行了`pip install -r requirements.txt`
- **API错误**：请检查`.env`中的API密钥是否正确，是否有足够的额度

## 许可证

MIT
