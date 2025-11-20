import json
from typing import Dict, Any, Optional

import psycopg2
from config import get_postgres_connection_string


# ---------- 内部工具 ----------
def _get_conn():
    """
    返回一个 psycopg 3 连接实例。
    调用者负责关闭（with 语法会自动关）。
    """
    return psycopg2.connect(get_postgres_connection_string())


# ---------- 对外 API ----------
def fetch_character_json(character_name: str) -> Optional[Dict[str, Any]]:
    sql = """
        SELECT row_to_json(t) AS result
        FROM (
        select cp.core_identity,cp.physical_profile,
        cp.sexual_profile,cp.psychological_profile 
        from character_profile cp 
        where cp.character_id = (
        select cm.character_id from character_main cm 
        where cm.name = %s
        limit 1
        )) t;
    """
    with _get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(sql,(character_name,))
            row = cur.fetchone()
            if row is None:
                return None
            return row[0]

def fetch_attributes_toward_protagonist(session_id: str) -> Optional[Dict[str, Any]]:
    sql = """
        SELECT attribute_name, attribute_value
        FROM public.attributes_toward_protagonist
        WHERE session_id = %s;
    """
    with _get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (session_id,))
            rows = cur.fetchall()
            if not rows:
                return None
            # 打包成字典
            return {row[0]: row[1] for row in rows}

def fetch_protagonist_profile() -> Optional[Dict[str, Any]]:
    sql = """
    select row_to_json(t) as protagonist from (
    select cm.name,cm.gender,pp.age,pp.personality,pp.occupation 
    from protagonist_profile pp
    left join character_main cm on pp.id = cm.character_id 
    ) t;
    """
    with _get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            row = cur.fetchone()
            if row is None:
                return None
            return row[0]

def fetch_all_character_ids() -> list[int]:
    """
    另一个示例：返回所有角色 id 列表
    """
    pass


# ---------- 简单自测 ----------
if __name__ == "__main__":
    cname = "戚冉"
    json_str = fetch_character_json(cname)
    if json_str:
        print(f"角色 {cname}：")
        print(json_str)
    else:
        print(f"角色 {cname} 不存在")