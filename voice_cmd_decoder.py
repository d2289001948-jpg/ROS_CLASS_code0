#!/usr/bin/env python3
# =============================================================================
# voice_cmd_decoder.py — 中文语音指令解码器
#
# 功能：将语音识别得到的自然语言文本解析为结构化意图列表。
#       流水线：文本预处理（去空格、中文数字转阿拉伯数字、结巴分词、去停用词）
#               -> 意图提取（匹配 go_to / pick / release 触发词 + 目标编号）
#
# 意图类型：
#   go_to   — 导航到目标点（触发词：移动、去、前往）
#   pick    — 抓取物体（触发词：抓取、拿起、抓、捡、取）
#   release — 放下物体（触发词：放下、放到、放、释放）
#
# 目标编号格式：支持阿拉伯数字（1-9）和中文数字（一、二、三...）
#   "前往A" -> 目标编号暂不支持字母（需配合 point_tokenizer 使用）
# =============================================================================

import jieba       # 中文分词库（pip install jieba）
import re


class VoiceCmdDecoder:
    """中文语音指令解码器：预处理 + 意图提取。"""

    # 停用词：分词后过滤掉的高频虚词
    stopwords = set(['的', '地', '得'])

    # 中文大写数字 -> 阿拉伯数字映射表
    chinese_to_arabic = {
        '零': 0, '一': 1, '二': 2, '三': 3, '四': 4,
        '五': 5, '六': 6, '七': 7, '八': 8, '九': 9,
        '十': 10, '百': 100, '千': 1000, '万': 10000, '亿': 100000000
    }

    def __init__(self):
        pass

    # -------------------------------------------------------------------------
    # 中文数字 -> 阿拉伯数字转换
    # -------------------------------------------------------------------------

    def chinese_to_arabic_number(self, chinese_num):
        """将中文数字字符串（如"一百二十三"）转换为阿拉伯数字（123）。"""
        total = 0
        r = 1
        # 从右向左扫描，处理进位（十、百、千、万、亿）
        for i in range(len(chinese_num) - 1, -1, -1):
            val = self.chinese_to_arabic[chinese_num[i]]
            if val == 10000 or val == 100000000:
                # 万/亿级别：若当前累积乘数 r 小于 val 则乘，否则除（防止重复进位）
                if r < val:
                    r *= val
                else:
                    r //= val
            else:
                total += r * val
        return total

    def replace_chinese_numbers(self, text):
        """将文本中所有中文数字替换为阿拉伯数字。
           例："去第一个点" -> "去第1个点"
        """
        pattern = re.compile(r'第?[一二三四五六七八九十百千万亿]+')
        matches = pattern.findall(text)
        for match in matches:
            num_str = match.lstrip('第')      # 去掉"第"字前缀
            if num_str:
                arabic = self.chinese_to_arabic_number(num_str)
                text = text.replace(match, str(arabic))
        return text

    # -------------------------------------------------------------------------
    # 文本预处理流水线
    # -------------------------------------------------------------------------

    def pre_process(self, text):
        """文本预处理：去空白 -> 中文数字转阿拉伯 -> 小写化 -> 结巴分词 -> 去停用词。"""
        text = re.sub(r'\s+', '', text)           # 去除所有空白字符
        text = self.replace_chinese_numbers(text)  # 中文数字 -> 阿拉伯数字
        text = text.lower()                        # 统一小写（处理英文 A/B）
        tokens = list(jieba.lcut(text))            # 结巴分词（精确模式）
        return [t for t in tokens if t not in self.stopwords]   # 过滤停用词

    # -------------------------------------------------------------------------
    # 意图提取
    # -------------------------------------------------------------------------

    def extract_intent(self, tokens):
        """从分词后的 token 列表中提取意图和目标编号。
           返回：[{'intent': 'go_to'|'pick'|'release', 'target': 数字}, ...]
        """
        intents = {
            'go_to':   ['移动', '去', '前往'],              # 导航触发词
            'pick':    ['抓取', '拿起', '抓', '捡', '取'],  # 抓取触发词
            'release': ['放下', '放到', '放', '释放']       # 释放触发词
        }
        result = []
        i = 0
        while i < len(tokens):
            for intent, triggers in intents.items():
                if tokens[i] in triggers:
                    # 找到触发词后，向后搜索紧跟的数字作为目标编号
                    j = i + 1
                    while j < len(tokens) and not tokens[j].isdigit():
                        j += 1
                    target_index = -1                     # 默认 -1 表示未找到编号
                    if j < len(tokens) and tokens[j].isdigit():
                        target_index = int(tokens[j])
                    result.append({'intent': intent, 'target': target_index})
                    i = j                                # 跳过已处理的目标编号
                    break
            else:
                i += 1
        return result

    # -------------------------------------------------------------------------
    # 对外接口
    # -------------------------------------------------------------------------

    def decode(self, text):
        """主入口：输入语音文本，返回意图列表。"""
        tokens = self.pre_process(text)
        return self.extract_intent(tokens)


# -------------------------------------------------------------------------
# 独立测试入口
# -------------------------------------------------------------------------
if __name__ == '__main__':
    decoder = VoiceCmdDecoder()
    user_input = input("请输入指令: ")
    print("解码结果:", decoder.decode(user_input))
