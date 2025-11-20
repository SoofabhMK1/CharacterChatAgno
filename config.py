import os
import yaml
from dotenv import load_dotenv

from agno.models.openai.like import OpenAILike

def load_yaml_config(config_path="config.yaml"):
    """辅助函数：加载 YAML 配置文件"""
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    return config

def get_postgres_connection_string():
    """
    从 config.yaml 和 .env 文件中加载数据库配置,
    并构建一个 SQLAlchemy/psycopg2 兼容的连接字符串。
    """
    # 确保环境变量已加载
    load_dotenv()
    config = load_yaml_config()

    try:
        db_config = config['db']
        host = db_config['PGHOST']
        port = db_config['PGPORT']
        database = db_config['PGDATABASE']
        user = db_config['PGUSER']
        
        # 从 config.yaml 获取密码对应的环境变量名
        password_env_var = db_config['PGPASSWORD']
        # 从 .env 文件中根据该名字获取实际的密码
        password = os.getenv(password_env_var)

        if not password:
            raise ValueError(f"错误: 请在 .env 文件中设置 {password_env_var} 环境变量。")

        # 构建标准的连接字符串
        connection_string = f"postgresql://{user}:{password}@{host}:{port}/{database}"
        # print("-> PostgreSQL 连接字符串构建成功。")
        return connection_string

    except KeyError as e:
        raise KeyError(f"错误: 配置文件 config.yaml 的 'db' 部分缺少键: {e}")

def get_llm_model(model_type="default"):
    """
    一个集中的函数，用于加载所有配置并初始化所有外部服务。
    返回一个包含已初始化服务的元组 (llm, mem0)。
    """
    # 1. 加载所有配置文件
    load_dotenv()
    config = load_yaml_config()
    
    # 2. 初始化 Chat LLM
    # -------------------
    if model_type == "light":
        chat_model_config = config['light_chat_model']
    elif model_type == "heavy":
        chat_model_config = config['heavy_chat_model']
    elif model_type == "think":
        chat_model_config = config['think_chat_model']
    else:
        chat_model_config = config['default_chat_model']
    chat_api_key_env = chat_model_config['api_key_env']
    chat_api_key = os.getenv(chat_api_key_env)
    
    if not chat_api_key:
        raise ValueError(f"错误: 请在 .env 文件中设置 {chat_api_key_env} 环境变量。")
        
    llm = OpenAILike(
        id=chat_model_config['model'],
        api_key=chat_api_key,
        base_url=chat_model_config['base_url'],
    )
    # print("-> Chat LLM 服务初始化成功。")

    return llm