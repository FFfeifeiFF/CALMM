

import re
from typing import Optional

def format_reward(predict_str: str) -> float:
   
    pattern = re.compile(
        r"<thinking>.*</thinking><answer>.*</answer>$",
        re.DOTALL | re.IGNORECASE
    )
    match_result = re.fullmatch(pattern, predict_str)
    
    
    score = 1.0 if (match_result and predict_str.count("</answer>") == 1) else 0
    return score


EMOTION_PATTERN = re.compile(r"Emotion:\s*([^<]+?)\s*</", re.IGNORECASE)
def extract_emotion_from_thinking(thinking: str) -> Optional[str]:
    """从thinking字段中提取情绪"""
    if not thinking:
        return None
    match = EMOTION_PATTERN.search(thinking)
    if match:
        return match.group(1).strip()
    return None

def emotion_reward(predict_str: str, emotion: str) -> float:
    predict_emotion = extract_emotion_from_thinking(predict_str)
    if predict_emotion is None:
        return 0
    predict_emotion = predict_emotion.lower()
    emotion = emotion.lower()
    return 1 if (emotion == predict_emotion or emotion in predict_emotion or predict_emotion in emotion) else 0

# ===================== 总打分（保持你原来的公式） =====================
def compute_score(data_source, solution_str, ground_truth, extra_info=None):
    format_score = format_reward(solution_str)
    emo_reward = emotion_reward(solution_str, extra_info['emotion'])

    print("format:",format_reward(solution_str))
    return  emo_reward * (1 + format_score + emo_reward)
