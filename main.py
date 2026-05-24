import argparse
import os
from agents import AnalysisAgent, CommentAgent
from config import DEFAULT_MODEL, DEFAULT_PROVIDER

def main():
    parser = argparse.ArgumentParser(description="多Agent代码注释工具，自动为Python代码添加详细中文注释")
    parser.add_argument("file_path", help="要处理的Python代码文件路径")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="使用的LLM模型")
    parser.add_argument("--provider", default=DEFAULT_PROVIDER, help="LLM提供商，可选openai或anthropic")
    
    args = parser.parse_args()
    
    # 检查文件是否存在
    if not os.path.exists(args.file_path):
        print(f"错误：文件 {args.file_path} 不存在")
        return
    
    # 检查文件是否是Python文件
    if not args.file_path.endswith(".py"):
        print("警告：目前仅支持Python文件")
    
    print("🔍 读取代码文件...")
    with open(args.file_path, "r", encoding="utf-8") as f:
        code = f.read()
    
    print("🔍 分析 Agent 工作中...")
    analysis_agent = AnalysisAgent(model=args.model, provider=args.provider)
    analysis = analysis_agent.analyze(code)
    
    print("✍️ 注释 Agent 工作中...")
    comment_agent = CommentAgent(model=args.model, provider=args.provider)
    commented_code = comment_agent.add_comments(code, analysis)
    
    # 保存修改后的文件
    with open(args.file_path, "w", encoding="utf-8") as f:
        f.write(commented_code)
    
    print(f"✅ 代码注释完成，已更新文件: {args.file_path}")

if __name__ == "__main__":
    main()
