#!/usr/bin/env python3
# =============================================================================
# point_tokenizer.py — 导航点关键词匹配器
#
# 功能：从文本中提取目标点标识（A 或 B），用于语音指令解析。
#       支持 "A"/"a"/"A点"/"a点" 等变体。
#
# 用法：作为模块被其他脚本 import 使用。
#       from point_tokenizer import PointTokenizer
#       tokenizer = PointTokenizer()
#       result = tokenizer.get_command("去A点")   # 返回 "A"
# =============================================================================

import re


class PointTokenizer:
    """从文本中匹配导航点 A 或 B 的标识符，返回 "A" / "B" / "NONE"。"""

    def __init__(self):
        # A 点匹配关键词列表
        self.key_a = ["A", "a", "A点", "a点"]
        # B 点匹配关键词列表
        self.key_b = ["B", "b", "B点", "b点"]

    def get_command(self, text):
        """
        输入文本，返回匹配到的导航点标识。
        参数：
            text — 语音识别后的文本字符串
        返回：
            "A"   — 匹配到 A 点
            "B"   — 匹配到 B 点
            "NONE" — 未匹配到任何导航点
        """
        text = str(text).replace(" ", "")   # 去除空格
        # 先匹配 A（A 优先级高于 B，避免 B 包含 A 的误匹配）
        for k in self.key_a:
            if k in text:
                return "A"
        # 再匹配 B
        for k in self.key_b:
            if k in text:
                return "B"
        return "NONE"
