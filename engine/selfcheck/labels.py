# -*- coding: utf-8 -*-
"""SelfCheck 风险标签与规则映射"""

LABELS = {
    "absolute_claim": {
        "name": "绝对化或误导性宣称",
        "level": "high",
        "fix": "将绝对化表述改为可验证的参数、认证或测试条件描述。",
    },
    "medical_claim": {
        "name": "医疗或功效宣称风险",
        "level": "blocker",
        "fix": "删除疾病治疗、预防或医学功效表述；确需使用时先确认资质与证据并人工复核。",
    },
    "guarantee_claim": {
        "name": "无法证实的保证或承诺",
        "level": "high",
        "fix": "把无条件保证改为有明确条件、期限和售后政策的描述。",
    },
    "certification_misleading": {
        "name": "认证或标志误导",
        "level": "blocker",
        "fix": "只展示真实有效的认证与标志，确保与证书、检测报告一致。",
    },
    "safety_info_missing": {
        "name": "安全警示或使用说明缺失",
        "level": "high",
        "fix": "补充安全警示、使用限制与说明书要点，并在页面突出展示。",
    },
    "language_mismatch": {
        "name": "目标市场语言不匹配",
        "level": "high",
        "fix": "提供目标市场官方语言版本，安全信息优先本地化。",
    },
    "certificate_inconsistency": {
        "name": "证书或型号信息不一致",
        "level": "blocker",
        "fix": "核对 listing 型号、证书型号与检测报告，统一或补齐对应文件。",
    },
    "symbol_missing": {
        "name": "合规标志或标签缺失",
        "level": "high",
        "fix": "按目标市场要求补齐 CE、WEEE、电池等标志与标签。",
    },
}


def label_for_rule(rule) -> str | None:
    """把规则卡片映射为风险标签，用于弱监督样本生成"""
    text = " ".join([
        rule.rule_id, rule.name, rule.group, rule.clause_text, rule.fix_template,
    ]).lower()
    if any(k in text for k in ["医疗", "治疗", "medical", "fda", "功效"]):
        return "medical_claim"
    if any(k in text for k in ["绝对化", "best", "safest", "100%", "第一", "最畅销"]):
        return "absolute_claim"
    if any(k in text for k in ["保证", "退款", "guarantee", "money back"]):
        return "guarantee_claim"
    if any(k in text for k in ["认证", "ce", "fcc", "证书", "伪造", "标志真实性"]):
        return "certification_misleading"
    if any(k in text for k in ["语言", "language", "本地化"]):
        return "language_mismatch"
    if any(k in text for k in ["型号", "一致", "certificate_model"]):
        return "certificate_inconsistency"
    if any(k in text for k in ["警示", "说明书", "安全", "警告", "回收", "标志", "标签"]):
        return "safety_info_missing" if "说明书" in text or "警示" in text else "symbol_missing"
    return None


def synthetic_samples() -> list[tuple[str, str]]:
    return [
        ("best safest 100% 最安全 第一 最畅销", "absolute_claim"),
        ("100% guaranteed perfect quality", "absolute_claim"),
        ("cure treat disease clinically proven doctor recommended", "medical_claim"),
        "治疗 治愈 医疗 医生推荐 抗癌 减肥",  # placeholder replaced below
        ("money back guarantee lifetime warranty 无条件退款 终身保修", "guarantee_claim"),
        ("CE FCC FDA certified 通过认证 权威认证", "certification_misleading"),
        ("说明书 安全警示 使用限制 警告 注意事项", "safety_info_missing"),
        ("德语说明书 法语说明书 本地语言 目标市场语言", "language_mismatch"),
        ("证书型号 检测报告型号 与listing型号不一致", "certificate_inconsistency"),
        ("CE标志 WEEE标志 电池回收标志 包装标签", "symbol_missing"),
    ]


# 修正上面一个元组写法（保持返回类型统一）
def get_synthetic_samples() -> list[tuple[str, str]]:
    out = []
    for item in synthetic_samples():
        if isinstance(item, tuple):
            out.append(item)
        else:
            out.append((item, "medical_claim"))
    return out