# -*- coding: utf-8 -*-
"""生成 CrossCheck 欧盟 3C 规则库 v0.1（60 条规则卡片结构化数据）"""
import csv
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE = os.path.dirname(os.path.abspath(__file__))
XLSX = os.path.join(BASE, "CrossCheck_欧盟3C规则库_v0.1.xlsx")
CSV = os.path.join(BASE, "CrossCheck_欧盟3C规则库_v0.1.csv")

# 字段：组 / rule_id / 规则名称 / 法规政策 / 条款章节 / 条款原文摘要 / 出处链接 / 版本 / 生效日期 /
#      适用市场 / 适用平台 / 适用品类 / 优先级 / 判定逻辑(JSON) / 一句话改法 / 关联案例 / 状态 / 负责人 / 备注
RULES = [
    # ============ A. GPSR 通用产品安全（7 条） ============
    ("A. GPSR 通用产品安全", "EU-GPSR-001", "欧盟负责人信息缺失", "GPSR (EU) 2023/988", "第三章 经济运营者义务",
     "投放欧盟市场的产品，须在产品或包装、随附文件上标明欧盟负责人的名称、地址与联系方式。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988", "EU 2023/988", "2024-12-13",
     "欧盟", "全平台", "3C 电子配件", "blocker",
     '{"type":"field_missing","fields":["eu_rep_name","eu_rep_address","eu_rep_contact"],"scope":["listing","packaging","manual"]}',
     "在 listing、包装与说明书补充欧盟负责人信息块（名称 + 地址 + 邮箱/电话），并与后台信息保持一致", "", "draft（待核验）", "待分配", "条款号与原文提交前按 EUR-Lex 核验"),
    ("A. GPSR 通用产品安全", "EU-GPSR-002", "制造商名称与地址缺失", "GPSR (EU) 2023/988", "第三章 经济运营者义务",
     "产品须标明制造商的名称、注册商号或注册商标及可联系的地址。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988", "EU 2023/988", "2024-12-13",
     "欧盟", "全平台", "3C 电子配件", "blocker",
     '{"type":"field_missing","fields":["manufacturer_name","manufacturer_address"],"scope":["listing","packaging","manual"]}',
     "在包装与说明书补齐制造商名称与地址；为欧盟外制造商时同时标注欧盟负责人", "", "draft（待核验）", "待分配", ""),
    ("A. GPSR 通用产品安全", "EU-GPSR-003", "安全警示与使用说明缺失", "GPSR (EU) 2023/988", "第二章 一般安全要求",
     "产品须以消费者易于理解的方式提供安全使用、警告与注意事项信息。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988", "EU 2023/988", "2024-12-13",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"keyword_missing","keywords":["警告","注意","请勿","远离火源","高温"],"scope":["manual","listing","packaging"]}',
     "按产品风险补充安全警示（高温、短路、儿童接触、充电限制等），并在主图/五点描述突出展示", "", "draft（待核验）", "待分配", ""),
    ("A. GPSR 通用产品安全", "EU-GPSR-004", "说明书语言不符合目标市场要求", "GPSR (EU) 2023/988", "第二章 一般安全要求",
     "安全信息与说明书须使用产品投放市场成员国的官方语言，且易于理解。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988", "EU 2023/988", "2024-12-13",
     "欧盟/德国/法国", "全平台", "3C 电子配件", "high",
     '{"type":"document_language","required":["DE","FR","IT","ES","EN"],"scope":["manual","package_insert"]}',
     "提供目标市场官方语言版本说明书；至少覆盖 DE/FR/IT/ES，多语言可合并排版", "", "draft（待核验）", "待分配", ""),
    ("A. GPSR 通用产品安全", "EU-GPSR-005", "产品型号/批次标识缺失", "GPSR (EU) 2023/988", "第二章 一般安全要求",
     "产品须带有可识别其型号、批次或序列号的信息，以保证可追溯性。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988", "EU 2023/988", "2024-12-13",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"field_missing","fields":["model_no","batch_no"],"scope":["product_label","packaging","listing"]}',
     "在机身铭牌、包装与 listing 参数中统一标注型号与批次号", "", "draft（待核验）", "待分配", ""),
    ("A. GPSR 通用产品安全", "EU-GPSR-006", "技术文件与符合性信息不完整", "GPSR (EU) 2023/988", "第四章 技术文件与追溯",
     "制造商须保存技术文件与符合性相关信息，并在监管要求时提供。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988", "EU 2023/988", "2024-12-13",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"document_missing","documents":["technical_file","conformity_info"],"scope":["supplier_docs"]}',
     "向供应商收集并归档技术文件（电路图、BOM、测试报告、DoC），建立型号-文件映射", "", "draft（待核验）", "待分配", ""),
    ("A. GPSR 通用产品安全", "EU-GPSR-007", "召回与安全沟通渠道缺失", "GPSR (EU) 2023/988", "第五章 召回与安全信息",
     "经营者须提供召回与安全信息沟通渠道，配合安全预警与召回。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0988", "EU 2023/988", "2024-12-13",
     "欧盟", "全平台", "3C 电子配件", "hint",
     '{"type":"field_missing","fields":["safety_contact","recall_notice_url"],"scope":["listing","manual","website"]}',
     "在详情页与说明书增加安全联系邮箱/网页，保留召回公告入口", "", "draft（待核验）", "待分配", ""),

    # ============ B. CE 标志与符合性（6 条） ============
    ("B. CE 标志与符合性", "EU-CE-001", "CE 标志缺失", "CE 标志规则（Decision 768/2008/EC 附件 II）", "附件 II 符合性标志",
     "适用 CE 标志的产品在投放市场前须加贴 CE 标志，表明符合适用欧盟协调法规。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32008D0768", "Decision 768/2008/EC", "按适用指令",
     "欧盟", "全平台", "3C 电子配件", "blocker",
     '{"type":"image_logo","target":"ce_mark","required":true,"scope":["product","packaging","manual"]}',
     "在产品铭牌/包装/说明书加贴合规 CE 标志，并确保技术文件支持", "", "draft（待核验）", "待分配", ""),
    ("B. CE 标志与符合性", "EU-CE-002", "CE 标志尺寸小于 5mm", "CE 标志规则（Decision 768/2008/EC 附件 II）", "附件 II 符合性标志",
     "CE 标志各字母高度须不小于 5mm；小件产品可例外但须清晰可辨。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32008D0768", "Decision 768/2008/EC", "按适用指令",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"image_logo_size","target":"ce_mark","min_height_mm":5,"scope":["product","packaging"]}',
     "放大 CE 标志至字母高度 ≥5mm；小件产品在包装上标注并保持清晰", "", "draft（待核验）", "待分配", ""),
    ("B. CE 标志与符合性", "EU-CE-003", "CE 标志不清晰或被遮挡", "CE 标志规则（Decision 768/2008/EC 附件 II）", "附件 II 符合性标志",
     "CE 标志须清晰可见、牢固、不易磨损，不得被其他标记遮挡。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32008D0768", "Decision 768/2008/EC", "按适用指令",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"image_quality","target":"ce_mark","checks":["visible","not_obscured","not_blurred"],"scope":["main_image","package"]}',
     "调整主图与包装拍摄角度，确保 CE 标志清晰完整、不被贴纸或文字覆盖", "", "draft（待核验）", "待分配", ""),
    ("B. CE 标志与符合性", "EU-CE-004", "欧盟符合性声明（DoC）缺失", "CE 标志规则（Decision 768/2008/EC 附件 II）", "附件 III 符合性声明",
     "制造商须起草并签署欧盟符合性声明，随产品提供或在说明书中给出获取方式。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32008D0768", "Decision 768/2008/EC", "按适用指令",
     "欧盟", "全平台", "3C 电子配件", "blocker",
     '{"type":"document_missing","documents":["eu_declaration_of_conformity"],"scope":["supplier_docs","manual"]}',
     "向供应商索取 DoC，并在说明书/详情页提供获取方式；建立 DoC 归档", "", "draft（待核验）", "待分配", ""),
    ("B. CE 标志与符合性", "EU-CE-005", "DoC 要素不完整", "CE 标志规则（Decision 768/2008/EC 附件 III）", "附件 III 符合性声明",
     "DoC 须包含产品标识、制造商信息、适用指令清单、协调标准、授权代表与签署信息。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32008D0768", "Decision 768/2008/EC", "按适用指令",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"document_fields","document":"eu_declaration_of_conformity","required":["product_id","manufacturer","directives","standards","representative","signature"]}',
     "按附件 III 模板补齐 DoC 要素，确保指令与标准清单覆盖实际产品", "", "draft（待核验）", "待分配", ""),
    ("B. CE 标志与符合性", "EU-CE-006", "非 CE 适用产品误标 CE", "CE 标志规则（Decision 768/2008/EC）", "适用范围",
     "CE 标志仅适用于受特定欧盟协调法规约束的产品，不得对非适用产品标注。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32008D0768", "Decision 768/2008/EC", "按适用指令",
     "欧盟", "全平台", "3C 电子配件", "blocker",
     '{"type":"logic_check","condition":"product_not_in_ce_scope","forbidden_mark":"ce_mark","scope":["product","packaging","listing"]}',
     "核对产品适用指令清单，非适用产品移除 CE 标志，避免误导", "", "draft（待核验）", "待分配", ""),

    # ============ C. LVD / EMC / RED（8 条） ============
    ("C. LVD / EMC / RED", "EU-LVD-001", "铭牌额定参数缺失", "低电压指令 2014/35/EU", "第 6 条 技术文件与标记",
     "电气产品须标注额定电压、功率/电流、型号与制造商等参数。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0035", "2014/35/EU", "2016-04-20",
     "欧盟", "全平台", "3C 电子配件（含电池）", "high",
     '{"type":"field_missing","fields":["rated_voltage","rated_power","model_no","manufacturer"],"scope":["product_label","packaging","listing"]}',
     "在铭牌与 listing 参数表补齐额定电压、功率/电流、型号与制造商", "", "draft（待核验）", "待分配", ""),
    ("C. LVD / EMC / RED", "EU-LVD-002", "电气安全说明与警示缺失", "低电压指令 2014/35/EU", "第 5 条 安全目标",
     "产品须提供电气安全使用说明，包括接线、接地、过载与防护要求。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0035", "2014/35/EU", "2016-04-20",
     "欧盟", "全平台", "3C 电子配件（含电池）", "high",
     '{"type":"keyword_missing","keywords":["接地","过载","防水","请勿拆卸","额定电压"],"scope":["manual"]}',
     "补充电气安全章节：接线示意图、接地要求、过载保护与拆解警告", "", "draft（待核验）", "待分配", ""),
    ("C. LVD / EMC / RED", "EU-LVD-003", "关键安全元器件无符合性证据", "低电压指令 2014/35/EU", "第 6 条 技术文件",
     "技术文件须包含关键安全元器件清单及其符合性证据（如认证证书）。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0035", "2014/35/EU", "2016-04-20",
     "欧盟", "全平台", "3C 电子配件（含电池）", "hint",
     '{"type":"document_missing","documents":["component_certificates","bom"],"scope":["supplier_docs"]}',
     "建立关键元器件 BOM 与证书映射（电源、适配器、电池、保险丝等）", "", "draft（待核验）", "待分配", ""),
    ("C. LVD / EMC / RED", "EU-EMC-001", "EMC 符合性声明/测试报告缺失", "电磁兼容指令 2014/30/EU", "第 6 条 技术文件",
     "设备须符合 EMC 要求，技术文件包含测试报告与符合性声明。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0030", "2014/30/EU", "2016-04-20",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"document_missing","documents":["emc_test_report","emc_doc"],"scope":["supplier_docs"]}',
     "向供应商索取 EMC 测试报告与 DoC，核对型号与报告一致", "", "draft（待核验）", "待分配", ""),
    ("C. LVD / EMC / RED", "EU-EMC-002", "安装与抗干扰说明缺失", "电磁兼容指令 2014/30/EU", "第 7 条 使用者信息",
     "说明书须提供安装、使用与抗干扰相关信息，确保预期电磁环境下正常工作。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0030", "2014/30/EU", "2016-04-20",
     "欧盟", "全平台", "3C 电子配件", "hint",
     '{"type":"keyword_missing","keywords":["干扰","屏蔽","安装距离","远离"],"scope":["manual"]}',
     "在说明书中增加抗干扰安装建议（与路由器/家电的间距、屏蔽线缆等）", "", "draft（待核验）", "待分配", ""),
    ("C. LVD / EMC / RED", "EU-RED-001", "无线设备频段与最大功率未标注", "无线电设备指令 2014/53/EU", "第 10 条 标记与说明书",
     "无线电设备须在包装或说明书中标注工作频段与最大射频功率。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0053", "2014/53/EU", "2016-06-13",
     "欧盟", "全平台", "3C 电子配件（无线）", "high",
     '{"type":"field_missing","fields":["frequency_bands","max_rf_power"],"scope":["packaging","manual","listing"]}',
     "在包装与说明书补充工作频段与最大射频功率；listing 参数同步", "", "draft（待核验）", "待分配", ""),
    ("C. LVD / EMC / RED", "EU-RED-002", "射频暴露距离说明缺失", "无线电设备指令 2014/53/EU", "第 10 条 说明书要求",
     "说明书须给出确保符合射频暴露限值的使用距离与安装要求。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0053", "2014/53/EU", "2016-06-13",
     "欧盟", "全平台", "3C 电子配件（无线）", "hint",
     '{"type":"keyword_missing","keywords":["射频暴露","距离","20cm","SAR"],"scope":["manual"]}',
     "补充射频暴露说明：建议使用距离（如 ≥20cm）与安装位置", "", "draft（待核验）", "待分配", ""),
    ("C. LVD / EMC / RED", "EU-EMC-003", "无线充电器共存与干扰信息缺失", "电磁兼容指令 2014/30/EU", "第 7 条 使用者信息",
     "无线充电设备须说明与其他无线设备的共存与干扰注意事项。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014L0030", "2014/30/EU", "2016-04-20",
     "欧盟", "全平台", "3C 电子配件（无线充电）", "hint",
     '{"type":"keyword_missing","keywords":["无线充电","共存","干扰","金属异物"],"scope":["manual","listing"]}',
     "补充无线充电共存说明：避免金属异物、与银行卡/植入器械保持距离", "", "draft（待核验）", "待分配", ""),

    # ============ D. RoHS（4 条） ============
    ("D. RoHS 有害物质", "EU-ROHS-001", "RoHS 符合性声明缺失", "RoHS 指令 2011/65/EU", "第 4 条 限制物质",
     "电子电气设备须符合 RoHS 有害物质限制要求，并提供符合性证据。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0065", "2011/65/EU", "2013-01-02",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"document_missing","documents":["rohs_declaration"],"scope":["supplier_docs"]}',
     "向供应商索取 RoHS 符合性声明，并与产品型号绑定归档", "", "draft（待核验）", "待分配", ""),
    ("D. RoHS 有害物质", "EU-ROHS-002", "均质材料有害物质超限", "RoHS 指令 2011/65/EU", "第 4 条 限制物质",
     "铅、汞、镉、六价铬、多溴联苯、多溴二苯醚等含量不得超过限值。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0065", "2011/65/EU", "2013-01-02",
     "欧盟", "全平台", "3C 电子配件", "blocker",
     '{"type":"document_missing","documents":["rohs_test_report"],"scope":["supplier_docs"],"note":"以第三方检测报告为准"}',
     "要求供应商提供均质材料检测报告；无报告产品提示送检", "", "draft（待核验）", "待分配", "涉及检测，仅提示不裁定"),
    ("D. RoHS 有害物质", "EU-ROHS-003", "RoHS 豁免条款引用缺失或过期", "RoHS 指令 2011/65/EU", "附件 III/IV 豁免",
     "使用豁免条款时，须在技术文件中引用对应豁免条目并确认其有效期。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0065", "2011/65/EU", "2013-01-02",
     "欧盟", "全平台", "3C 电子配件", "hint",
     '{"type":"document_fields","document":"rohs_declaration","required":["exemption_ref","expiry_date"]}',
     "核对豁免条目与有效期；豁免到期前完成替代方案评估", "", "draft（待核验）", "待分配", ""),
    ("D. RoHS 有害物质", "EU-ROHS-004", "供应商 RoHS 检测报告缺失", "RoHS 指令 2011/65/EU", "第 6 条 技术文件",
     "技术文件须包含供应链 RoHS 检测报告与材料声明。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0065", "2011/65/EU", "2013-01-02",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"document_missing","documents":["supplier_rohs_report","material_declaration"],"scope":["supplier_docs"]}',
     "建立供应商报告收集清单（按物料/型号），缺报告物料标记风险", "", "draft（待核验）", "待分配", ""),

    # ============ E. REACH（4 条） ============
    ("E. REACH 化学法规", "EU-REACH-001", "SVHC 含量超 0.1% 未披露", "REACH (EC) 1907/2006", "第 33 条 信息传递",
     "物品中 SVHC 含量超过 0.1%（重量比）时，须向接收方提供安全使用信息。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006R1907", "(EC) 1907/2006", "2007-06-01",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"document_missing","documents":["svhc_declaration"],"scope":["supplier_docs","listing"]}',
     "向供应商索取 SVHC 声明；含 SVHC 的产品在详情页/说明书披露物质名称", "", "draft（待核验）", "待分配", ""),
    ("E. REACH 化学法规", "EU-REACH-002", "SCIP 数据库通报号缺失", "REACH (EC) 1907/2006", "第 9 条 SCIP 通报（废物框架指令）",
     "含 SVHC 的物品在投放欧盟市场前须向 ECHA SCIP 数据库提交通报。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006R1907", "(EC) 1907/2006", "2021-01-05",
     "欧盟", "全平台", "3C 电子配件", "hint",
     '{"type":"field_missing","fields":["scip_number"],"scope":["supplier_docs"]}',
     "向供应商收集 SCIP 通报号；未通报的含 SVHC 产品提示补报", "", "draft（待核验）", "待分配", ""),
    ("E. REACH 化学法规", "EU-REACH-003", "安全使用说明/暴露场景缺失", "REACH (EC) 1907/2006", "第 31/33 条 信息传递",
     "根据物质风险提供安全使用说明（SDS 或暴露场景），并随供应链传递。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006R1907", "(EC) 1907/2006", "2007-06-01",
     "欧盟", "全平台", "3C 电子配件", "hint",
     '{"type":"document_missing","documents":["sds","exposure_scenario"],"scope":["supplier_docs"]}',
     "收集 SDS/暴露场景，并在说明书中体现相关安全使用要求", "", "draft（待核验）", "待分配", ""),
    ("E. REACH 化学法规", "EU-REACH-004", "附件 XVII 限制物质核查缺失", "REACH (EC) 1907/2006", "附件 XVII 限制清单",
     "产品材料不得含有附件 XVII 限制清单中超出限值的物质。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006R1907", "(EC) 1907/2006", "2007-06-01",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"document_missing","documents":["reach_restricted_substances_check"],"scope":["supplier_docs"]}',
     "按附件 XVII 清单（如邻苯、PAHs、镍释放）逐项核查供应商声明", "", "draft（待核验）", "待分配", ""),

    # ============ F. WEEE（4 条） ============
    ("F. WEEE 电子废弃物", "EU-WEEE-001", "打叉带轮垃圾桶标志缺失", "WEEE 指令 2012/19/EU", "附件 IV 标志",
     "电子电气设备须标注打叉带轮垃圾桶标志，提示不得作为未分类生活垃圾处理。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012L0019", "2012/19/EU", "2014-02-14",
     "欧盟", "全平台", "3C 电子配件", "blocker",
     '{"type":"image_logo","target":"weee_crossed_out_bin","required":true,"scope":["product","packaging","manual"]}',
     "在产品/包装/说明书加贴打叉带轮垃圾桶标志，确保清晰可见", "", "draft（待核验）", "待分配", ""),
    ("F. WEEE 电子废弃物", "EU-WEEE-002", "WEEE 生产者注册号缺失", "WEEE 指令 2012/19/EU", "第 16 条 生产者注册",
     "生产者须在成员国完成 WEEE 注册并承担回收责任，注册号应在需要时提供。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012L0019", "2012/19/EU", "2014-02-14",
     "欧盟/德国/法国", "全平台", "3C 电子配件", "high",
     '{"type":"field_missing","fields":["weee_registration_no"],"scope":["supplier_docs","listing"]}',
     "向供应商/生产者索取各国 WEEE 注册号，建立国家-注册号台账", "", "draft（待核验）", "待分配", ""),
    ("F. WEEE 电子废弃物", "EU-WEEE-003", "WEEE 标志不符合 EN 50419", "WEEE 指令 2012/19/EU", "附件 IV / EN 50419",
     "WEEE 标志须符合 EN 50419 的图形、比例与位置要求（含横杠标识）。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012L0019", "2012/19/EU", "2014-02-14",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"image_logo_spec","target":"weee_crossed_out_bin","standard":"EN 50419","scope":["product","packaging"]}',
     "按 EN 50419 重绘标志（实心横杠、正确比例），替换不合规素材", "", "draft（待核验）", "待分配", ""),
    ("F. WEEE 电子废弃物", "EU-WEEE-004", "回收处置说明缺失", "WEEE 指令 2012/19/EU", "第 14 条 使用者信息",
     "说明书须告知使用者如何回收处置废弃设备及回收体系信息。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012L0019", "2012/19/EU", "2014-02-14",
     "欧盟", "全平台", "3C 电子配件", "hint",
     '{"type":"keyword_missing","keywords":["回收","废弃","WEEE","垃圾分类"],"scope":["manual","listing"]}',
     "在说明书中增加回收处置章节与当地回收点指引", "", "draft（待核验）", "待分配", ""),

    # ============ G. 电池法规（6 条） ============
    ("G. 电池法规", "EU-BAT-001", "电池容量/电压标识缺失", "电池法规 (EU) 2023/1542", "第 13 条 标签与标识",
     "电池须标注容量（mAh/Ah）与额定电压等关键参数。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1542", "(EU) 2023/1542", "2024-02-18",
     "欧盟", "全平台", "3C 电子配件（含电池）", "high",
     '{"type":"field_missing","fields":["battery_capacity","battery_voltage"],"scope":["battery_label","packaging","listing"]}',
     "在电池本体/包装/listing 标注容量（mAh/Ah）与额定电压", "", "draft（待核验）", "待分配", ""),
    ("G. 电池法规", "EU-BAT-002", "电池化学符号缺失", "电池法规 (EU) 2023/1542", "第 13 条 标签与标识",
     "电池须标注化学体系符号（如 Li-ion、LiFePO4、NiMH 等）。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1542", "(EU) 2023/1542", "2024-02-18",
     "欧盟", "全平台", "3C 电子配件（含电池）", "blocker",
     '{"type":"image_logo","target":"battery_chemistry_symbol","required":true,"scope":["battery_label","packaging"]}',
     "在电池标签与包装加注化学体系符号（Li-ion 等），与实际体系一致", "", "draft（待核验）", "待分配", ""),
    ("G. 电池法规", "EU-BAT-003", "电池分类收集与回收标志缺失", "电池法规 (EU) 2023/1542", "第 13 条 标签与标识",
     "电池须标注分类收集标志（打叉带轮垃圾桶）及回收要求。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1542", "(EU) 2023/1542", "2024-02-18",
     "欧盟", "全平台", "3C 电子配件（含电池）", "blocker",
     '{"type":"image_logo","target":"battery_collection_bin","required":true,"scope":["battery_label","packaging","manual"]}',
     "加贴电池分类收集标志，并在说明书中说明回收渠道", "", "draft（待核验）", "待分配", ""),
    ("G. 电池法规", "EU-BAT-004", "电池护照/二维码信息缺失", "电池法规 (EU) 2023/1542", "第 77 条 电池护照",
     "自 2027 年 2 月 18 日起，投放市场的电池须具备可访问的电池护照（二维码）。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1542", "(EU) 2023/1542", "2027-02-18",
     "欧盟", "全平台", "3C 电子配件（含电池）", "hint",
     '{"type":"field_missing","fields":["battery_passport_qr"],"scope":["battery_label"]}',
     "提前规划电池护照二维码与数据字段，2027-02-18 前完成上线", "", "draft（待核验）", "待分配", "分阶段实施，以官方时间表为准"),
    ("G. 电池法规", "EU-BAT-005", "电池碳足迹声明缺失", "电池法规 (EU) 2023/1542", "第 7 条 碳足迹",
     "按法规实施时间表，特定电池类型须提供碳足迹声明与性能等级信息。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1542", "(EU) 2023/1542", "按实施时间表",
     "欧盟", "全平台", "3C 电子配件（含电池）", "hint",
     '{"type":"document_missing","documents":["battery_carbon_footprint"],"scope":["supplier_docs"]}',
     "向电池供应商索取碳足迹数据，按实施时间表补充声明", "", "draft（待核验）", "待分配", "适用电池类型与时间以官方为准"),
    ("G. 电池法规", "EU-BAT-006", "电池安全警示与儿童防护说明缺失", "电池法规 (EU) 2023/1542", "第 13 条 安全信息",
     "电池须提供安全使用、充电、储存与儿童防护相关警示。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1542", "(EU) 2023/1542", "2024-02-18",
     "欧盟", "全平台", "3C 电子配件（含电池）", "high",
     '{"type":"keyword_missing","keywords":["儿童","吞咽","过热","膨胀","请勿拆解"],"scope":["manual","packaging","listing"]}',
     "补充电池安全警示：远离儿童、禁止吞咽、避免过热与机械损伤", "", "draft（待核验）", "待分配", ""),

    # ============ H. 包装与 EPR（6 条） ============
    ("H. 包装与 EPR", "EU-PKG-001", "包装材质标识缺失", "包装与包装废弃物法规 (EU) 2025/40", "第 12 条 包装标识",
     "包装须按材质标注对应标识，便于分类回收。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025R0040", "(EU) 2025/40", "2026-08-12",
     "欧盟", "全平台", "3C 电子配件", "high",
     '{"type":"image_logo","target":"packaging_material_code","required":true,"scope":["packaging"]}',
     "按材质（纸/塑料/金属）加注回收标识与材质代码", "", "draft（待核验）", "待分配", "PPWR 分阶段适用"),
    ("H. 包装与 EPR", "EU-PKG-002", "德国 LUCID/VerpackG 注册号缺失", "德国包装法 VerpackG / LUCID", "注册义务",
     "向德国市场销售带包装商品的生产者须在 LUCID 包装登记处注册并申报包装数量。",
     "https://lucid.verpackungsregister.org/", "VerpackG", "2022-07-01",
     "德国", "全平台", "3C 电子配件", "blocker",
     '{"type":"field_missing","fields":["lucid_registration_no"],"scope":["supplier_docs","listing"]}',
     "在 LUCID 完成注册并取得注册号；确认包装数量申报与回收合同", "", "draft（待核验）", "待分配", ""),
    ("H. 包装与 EPR", "EU-PKG-003", "法国 Triman 标志缺失", "法国 AGEC 法 / 包装 EPR", "Triman 标识要求",
     "在法国销售的包装须标注 Triman 标志及分类指引。",
     "https://www.ademe.fr/", "AGEC", "2022-01-01",
     "法国", "全平台", "3C 电子配件", "high",
     '{"type":"image_logo","target":"triman_logo","required":true,"scope":["packaging","listing"]}',
     "按法国要求加贴 Triman 标志与分类信息，更新包装设计", "", "draft（待核验）", "待分配", ""),
    ("H. 包装与 EPR", "EU-PKG-004", "意大利包装环境标签缺失", "意大利包装标签法规", "环境标签要求",
     "在意大利销售的包装须标注材质与环境标签信息。",
     "https://www.mase.gov.it/", "意大利包装法", "2023-01-01",
     "意大利", "全平台", "3C 电子配件", "high",
     '{"type":"image_logo","target":"italy_packaging_label","required":true,"scope":["packaging"]}',
     "按意大利要求补充包装环境标签（材质+回收指引）", "", "draft（待核验）", "待分配", ""),
    ("H. 包装与 EPR", "EU-EPR-001", "电子电器 EPR 注册号缺失", "各国 EPR 生产者责任延伸法规", "注册与申报",
     "在欧盟成员国销售电子电气产品须完成相应 EPR 注册（如德国 ElektroG、法国 DEEE）。",
     "https://eur-lex.europa.eu/", "各国 EPR", "按各国规定",
     "欧盟/德国/法国", "全平台", "3C 电子配件", "blocker",
     '{"type":"field_missing","fields":["epr_registration_no"],"scope":["supplier_docs","listing"]}',
     "按销售国家逐一办理 EPR 注册，建立国家-注册号-有效期台账", "", "draft（待核验）", "待分配", ""),
    ("H. 包装与 EPR", "EU-EPR-002", "EPR 回收责任声明缺失", "各国 EPR 法规", "回收责任",
     "生产者须与回收体系签约并承担回收费用，相关信息应在需要时提供。",
     "https://eur-lex.europa.eu/", "各国 EPR", "按各国规定",
     "欧盟", "全平台", "3C 电子配件", "hint",
     '{"type":"document_missing","documents":["epr_contract","epr_declaration"],"scope":["supplier_docs"]}',
     "归档 EPR 回收合同与申报凭证，确保在售期有效", "", "draft（待核验）", "待分配", ""),

    # ============ I. 能效（4 条） ============
    ("I. 能效与生态设计", "EU-ERP-001", "能效标签缺失", "能效标签法规 (EU) 2017/1369", "第 3 条 标签义务",
     "适用能效标签的产品须在销售点展示能效标签，并向消费者提供能效信息。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R1369", "(EU) 2017/1369", "2017-08-01",
     "欧盟", "全平台", "3C 电子配件（适用产品）", "high",
     '{"type":"image_logo","target":"energy_label","required":true,"scope":["listing","packaging","product"]}',
     "在 listing 主图与包装展示对应能效标签，参数与 EPREL 一致", "", "draft（待核验）", "待分配", "适用产品清单见法规附件"),
    ("I. 能效与生态设计", "EU-ERP-002", "EPREL 注册号缺失", "能效标签法规 (EU) 2017/1369", "第 4 条 产品数据库",
     "供应商须在 EPREL 数据库注册产品并提供注册号。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R1369", "(EU) 2017/1369", "2017-08-01",
     "欧盟", "全平台", "3C 电子配件（适用产品）", "high",
     '{"type":"field_missing","fields":["eprel_registration_no"],"scope":["supplier_docs","listing"]}',
     "在 EPREL 完成注册，取得注册号并在 listing 中引用", "", "draft（待核验）", "待分配", ""),
    ("I. 能效与生态设计", "EU-ERP-003", "能效等级/功耗信息与实际不一致", "能效标签法规 (EU) 2017/1369", "第 6 条 供应商义务",
     "供应商提供的能效等级、功耗参数须与 EPREL 备案和测试报告一致。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R1369", "(EU) 2017/1369", "2017-08-01",
     "欧盟", "全平台", "3C 电子配件（适用产品）", "blocker",
     '{"type":"document_consistency","fields":["energy_class","power_consumption"],"compare":["listing","eplrel","test_report"]}',
     "核对 listing、标签与测试报告的能效参数，统一口径后更新", "", "draft（待核验）", "待分配", ""),
    ("I. 能效与生态设计", "EU-ERP-004", "生态设计信息（待机功耗）缺失", "生态设计指令 2009/125/EC", "实施措施",
     "适用产品须满足生态设计实施措施要求，并提供待机/关机功耗等信息。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32009L0125", "2009/125/EC", "按实施措施",
     "欧盟", "全平台", "3C 电子配件（适用产品）", "hint",
     '{"type":"field_missing","fields":["standby_power","off_mode_power"],"scope":["manual","listing"]}',
     "补充待机/关机功耗与生态设计信息，确保符合实施措施限值", "", "draft（待核验）", "待分配", "具体限值见产品实施条例"),

    # ============ J. 通用充电器（3 条） ============
    ("J. 通用充电器", "EU-UCC-001", "适用设备未采用 USB-C 接口", "通用充电器指令 (EU) 2022/2380", "统一接口要求",
     "特定类别设备（手机、平板、数码相机、耳机等）须配备 USB-C 充电接口。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022L2380", "(EU) 2022/2380", "2024-12-28",
     "欧盟", "全平台", "3C 电子配件（适用设备）", "high",
     '{"type":"field_check","fields":["charging_port"],"expected":"USB-C","scope":["product","listing"]}',
     "核对适用设备充电接口；非 USB-C 的旧型号在过渡期内评估替换", "", "draft（待核验）", "待分配", ""),
    ("J. 通用充电器", "EU-UCC-002", "充电功率/协议未标注", "通用充电器指令 (EU) 2022/2380", "消费者信息",
     "须向消费者说明支持的充电功率范围与充电协议（如 USB PD）。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022L2380", "(EU) 2022/2380", "2024-12-28",
     "欧盟", "全平台", "3C 电子配件（适用设备）", "high",
     '{"type":"field_missing","fields":["charging_power_range","charging_protocol"],"scope":["listing","manual","packaging"]}',
     "在 listing 与说明书中标注充电功率范围与协议支持", "", "draft（待核验）", "待分配", ""),
    ("J. 通用充电器", "EU-UCC-003", "不含充电器销售未明示", "通用充电器指令 (EU) 2022/2380", "销售方式",
     "如不随设备提供充电器，须在销售时明确告知消费者。",
     "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022L2380", "(EU) 2022/2380", "2024-12-28",
     "欧盟", "全平台", "3C 电子配件（适用设备）", "hint",
     '{"type":"field_missing","fields":["charger_included_flag"],"scope":["listing","packaging"]}',
     "在 listing 明确标注「不含充电器」，并在包装/说明书中提示", "", "draft（待核验）", "待分配", ""),

    # ============ K. Amazon 平台规则（8 条） ============
    ("K. Amazon 平台规则", "AMZ-EU-001", "标题含绝对化用语", "Amazon 商品详情页政策", "标题与宣称规范",
     "商品标题与五点描述不得使用 best、safest、100%、perfect 等绝对化或误导性表述。",
     "https://sellercentral.amazon.com/", "Amazon 政策（持续更新）", "持续更新",
     "欧盟/德国/法国", "Amazon", "3C 电子配件", "blocker",
     '{"type":"keyword_regex","patterns":["best\\\\b","safest","100%","perfect","No.1","第一","最安全","最畅销"],"scope":["title","bullet_points","description"]}',
     "替换绝对化用语为可验证描述（如「通过 CE 认证」「支持 15W 快充」）", "", "draft（待核验）", "待分配", ""),
    ("K. Amazon 平台规则", "AMZ-EU-002", "主图非纯白底或含文字水印", "Amazon 图片政策", "主图规范",
     "主图须为纯白背景，产品占图幅 85% 以上，不得包含文字、水印、边框或多余道具。",
     "https://sellercentral.amazon.com/", "Amazon 政策（持续更新）", "持续更新",
     "欧盟/德国/法国", "Amazon", "3C 电子配件", "high",
     '{"type":"image_check","checks":["white_background","no_text","no_watermark","product_ratio_ge_85"],"scope":["main_image"]}',
     "重拍/处理主图为纯白底、无文字水印，产品占比 ≥85%", "", "draft（待核验）", "待分配", ""),
    ("K. Amazon 平台规则", "AMZ-EU-003", "Listing 未展示欧盟负责人信息", "Amazon 欧盟合规政策", "欧盟负责人信息展示",
     "在欧盟销售的商品须在详情页或包装上展示欧盟负责人信息，Amazon 要求后台与详情页一致。",
     "https://sellercentral.amazon.com/", "Amazon 政策（持续更新）", "持续更新",
     "欧盟", "Amazon", "3C 电子配件", "blocker",
     '{"type":"field_missing","fields":["eu_rep_name","eu_rep_address","eu_rep_contact"],"scope":["listing","seller_central"]}',
     "在 Seller Central 填写欧盟负责人信息，并同步到详情页与包装", "", "draft（待核验）", "待分配", ""),
    ("K. Amazon 平台规则", "AMZ-EU-004", "认证标志图片失真或疑似伪造", "Amazon 合规政策", "认证与标志真实性",
     "商品图片中的 CE、WEEE、电池等认证标志须真实、清晰，不得通过 PS 伪造或夸大。",
     "https://sellercentral.amazon.com/", "Amazon 政策（持续更新）", "持续更新",
     "欧盟", "Amazon", "3C 电子配件", "blocker",
     '{"type":"image_check","checks":["logo_authenticity","no_excessive_editing","matches_certificate"],"scope":["main_image","a_plus"]}',
     "使用真实产品实拍图；认证标志与证书一致，删除过度修图素材", "", "draft（待核验）", "待分配", ""),
    ("K. Amazon 平台规则", "AMZ-EU-005", "Listing 缺少目标市场语言", "Amazon 本地化政策", "语言要求",
     "欧盟各站点 listing 须使用当地语言，关键安全信息须可理解。",
     "https://sellercentral.amazon.com/", "Amazon 政策（持续更新）", "持续更新",
     "德国/法国/意大利/西班牙", "Amazon", "3C 电子配件", "high",
     '{"type":"text_language","required":["DE","FR","IT","ES"],"scope":["title","bullet_points","description","a_plus"]}',
     "按站点提供本地语言版本 listing；安全信息优先本地化", "", "draft（待核验）", "待分配", ""),
    ("K. Amazon 平台规则", "AMZ-EU-006", "电池产品信息未标注", "Amazon 电池产品政策", "电池信息要求",
     "含电池商品须在 listing 中标注电池类型、容量、数量与是否随附。",
     "https://sellercentral.amazon.com/", "Amazon 政策（持续更新）", "持续更新",
     "欧盟", "Amazon", "3C 电子配件（含电池）", "high",
     '{"type":"field_missing","fields":["battery_type","battery_capacity","battery_count","battery_included"],"scope":["listing"]}',
     "在 listing 属性与五点描述补充电池类型、容量、数量与随附信息", "", "draft（待核验）", "待分配", ""),
    ("K. Amazon 平台规则", "AMZ-EU-007", "产品描述与证书型号不一致", "Amazon 合规审核", "型号一致性",
     "listing 宣称的型号、认证与提交的证书/检测报告须一致。",
     "https://sellercentral.amazon.com/", "Amazon 政策（持续更新）", "持续更新",
     "欧盟", "Amazon", "3C 电子配件", "blocker",
     '{"type":"document_consistency","fields":["model_no","certificate_model"],"compare":["listing","certificate","test_report"]}',
     "核对 listing 型号与证书型号，不一致时更正或补充对应型号证书", "", "draft（待核验）", "待分配", ""),
    ("K. Amazon 平台规则", "AMZ-EU-008", "安全警告未突出展示", "Amazon 商品安全政策", "安全警告展示",
     "涉及安全的警告须在五点描述与图片中突出展示，不得仅藏在说明书。",
     "https://sellercentral.amazon.com/", "Amazon 政策（持续更新）", "持续更新",
     "欧盟", "Amazon", "3C 电子配件", "high",
     '{"type":"keyword_missing","keywords":["警告","注意","儿童","高温","充电"],"scope":["bullet_points","main_image","a_plus"]}',
     "在五点描述前两条与 A+ 图片中突出安全警告", "", "draft（待核验）", "待分配", ""),
]

HEADERS = ["序号", "规则组", "规则ID", "规则名称", "法规/政策", "条款号/章节", "条款原文（摘要）", "出处链接", "版本",
           "生效日期", "适用市场", "适用平台", "适用品类", "优先级", "判定逻辑（JSON）", "一句话改法（fix_template）",
           "关联判罚案例", "状态", "负责人", "备注"]
KEYS = ["group", "rule_id", "name", "regulation", "clause", "clause_text", "source_url", "version", "effective",
        "market", "platform", "category", "priority", "detect_logic", "fix_template", "case_refs", "status", "owner", "note"]

assert len(RULES) == 60, "规则数量应为 60，当前 %d" % len(RULES)

# ---------- Excel ----------
wb = Workbook()
ws = wb.active
ws.title = "规则库 v0.1"

head_fill = PatternFill("solid", fgColor="1D5C9E")
head_font = Font(name="微软雅黑", size=9, bold=True, color="FFFFFF")
body_font = Font(name="微软雅黑", size=9, color="1F2933")
thin = Side(style="thin", color="D0D7E2")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(vertical="top", wrap_text=True)
center = Alignment(horizontal="center", vertical="center", wrap_text=True)

for j, h in enumerate(HEADERS, 1):
    c = ws.cell(row=1, column=j, value=h)
    c.fill = head_fill
    c.font = head_font
    c.alignment = center
    c.border = border

for i, rule in enumerate(RULES, 2):
    values = [i - 1] + list(rule)
    for j, v in enumerate(values, 1):
        c = ws.cell(row=i, column=j, value=v)
        c.font = body_font
        c.alignment = wrap
        c.border = border
    # 优先级配色
    p = rule[12]
    fill = {"blocker": "FDECEC", "high": "FDF3E7", "hint": "EAF5F1"}.get(p)
    if fill:
        ws.cell(row=i, column=14).fill = PatternFill("solid", fgColor=fill)

widths = [5, 16, 14, 22, 20, 16, 40, 34, 14, 12, 12, 10, 16, 9, 50, 40, 12, 14, 8, 20]
for j, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(j)].width = w
ws.freeze_panes = "A2"
ws.auto_filter.ref = "A1:T61"
ws.row_dimensions[1].height = 30

# ---------- 统计 sheet ----------
ws2 = wb.create_sheet("统计与说明")
ws2["A1"] = "CrossCheck 欧盟 3C 规则库 v0.1 · 统计与说明"
ws2["A1"].font = Font(name="微软雅黑", size=14, bold=True, color="1D5C9E")
notes = [
    ("生成日期", "2026-12-02"),
    ("规则总数", "60 条"),
    ("适用场景", "欧盟市场 · 3C 电子配件（含电池/无线类）· 全平台（含 Amazon 专项）"),
    ("规则作者", "CrossCheck 团队（规则与内容组）"),
    ("当前状态", "draft（待核验）：条款号、原文与案例需按官方来源逐条核验后转 verified"),
    ("质量闸门", "① 无出处链接不入库；② 每条规则须有真实案例或官方说明支撑；③ 规则变更必须走版本，历史检查记录按当时版本解释"),
    ("字段说明", "判定逻辑为 JSON，供判定引擎执行；fix_template 为「一句话改法」，生成整改包时引用"),
    ("免责声明", "本表为规则库初稿模板，法规摘要仅供内部开发使用，正式上线前须按 EUR-Lex / 官方公告核对原文与生效日期"),
]
r = 3
for k, v in notes:
    ws2.cell(row=r, column=1, value=k).font = Font(name="微软雅黑", size=10, bold=True)
    ws2.cell(row=r, column=2, value=v).font = Font(name="微软雅黑", size=10)
    ws2.cell(row=r, column=2).alignment = Alignment(wrap_text=True, vertical="top")
    r += 1

# 分组统计
ws2.cell(row=r + 1, column=1, value="分组统计").font = Font(name="微软雅黑", size=12, bold=True, color="1D5C9E")
r += 2
ws2.cell(row=r, column=1, value="规则组").font = Font(name="微软雅黑", size=10, bold=True)
ws2.cell(row=r, column=2, value="数量").font = Font(name="微软雅黑", size=10, bold=True)
ws2.cell(row=r, column=3, value="blocker").font = Font(name="微软雅黑", size=10, bold=True)
ws2.cell(row=r, column=4, value="high").font = Font(name="微软雅黑", size=10, bold=True)
ws2.cell(row=r, column=5, value="hint").font = Font(name="微软雅黑", size=10, bold=True)
r += 1
from collections import OrderedDict
groups = OrderedDict()
for rule in RULES:
    g = rule[0]
    groups.setdefault(g, {"count": 0, "blocker": 0, "high": 0, "hint": 0})
    groups[g]["count"] += 1
    groups[g][rule[12]] += 1
for g, d in groups.items():
    ws2.cell(row=r, column=1, value=g).font = Font(name="微软雅黑", size=10)
    ws2.cell(row=r, column=2, value=d["count"]).font = Font(name="微软雅黑", size=10)
    ws2.cell(row=r, column=3, value=d["blocker"]).font = Font(name="微软雅黑", size=10)
    ws2.cell(row=r, column=4, value=d["high"]).font = Font(name="微软雅黑", size=10)
    ws2.cell(row=r, column=5, value=d["hint"]).font = Font(name="微软雅黑", size=10)
    r += 1
ws2.cell(row=r, column=1, value="合计").font = Font(name="微软雅黑", size=10, bold=True)
ws2.cell(row=r, column=2, value=len(RULES)).font = Font(name="微软雅黑", size=10, bold=True)
ws2.column_dimensions["A"].width = 28
ws2.column_dimensions["B"].width = 70
ws2.column_dimensions["C"].width = 10
ws2.column_dimensions["D"].width = 10
ws2.column_dimensions["E"].width = 10

# ---------- 字段说明 sheet ----------
ws3 = wb.create_sheet("字段说明")
ws3["A1"] = "字段说明"
ws3["A1"].font = Font(name="微软雅黑", size=14, bold=True, color="1D5C9E")
field_docs = [
    ("序号", "规则序号 1–60"),
    ("规则组", "按法规/主题分组，便于分批建设与统计"),
    ("规则ID", "唯一标识：市场-主题-序号，如 EU-GPSR-001"),
    ("规则名称", "一句话说明规则约束的问题"),
    ("法规/政策", "规则依据的法规、指令或平台政策"),
    ("条款号/章节", "对应条款（草案阶段为章节级引用，提交前按官方原文核对）"),
    ("条款原文（摘要）", "条款要求摘要（非逐字原文，正式入库须替换为原文摘录）"),
    ("出处链接", "官方来源链接（EUR-Lex / 官方机构 / 平台政策）"),
    ("版本", "法规或政策版本"),
    ("生效日期", "规则适用起始日期；分阶段实施的以官方时间表为准"),
    ("适用市场", "规则适用的国家/地区"),
    ("适用平台", "适用的电商平台（全平台 / Amazon 等）"),
    ("适用品类", "适用的商品品类"),
    ("优先级", "blocker（一票否决）/ high（高风险）/ hint（提示）"),
    ("判定逻辑（JSON）", "机器判定配置：字段缺失、关键词正则、图像标志检测、文档一致性等"),
    ("一句话改法（fix_template）", "可直接执行的整改动作，生成整改包时引用"),
    ("关联判罚案例", "关联案例 ID（案例库建设中，待补充）"),
    ("状态", "draft（待核验）/ verified（已核验）/ deprecated（已废止）"),
    ("负责人", "规则维护人"),
    ("备注", "补充说明与风险提示"),
]
for j, h in enumerate(["字段", "说明"], 1):
    c = ws3.cell(row=1, column=j, value=h)
    c.fill = head_fill
    c.font = head_font
    c.border = border
for i, (k, v) in enumerate(field_docs, 2):
    ws3.cell(row=i, column=1, value=k).font = Font(name="微软雅黑", size=10, bold=True)
    ws3.cell(row=i, column=2, value=v).font = Font(name="微软雅黑", size=10)
    ws3.cell(row=i, column=2).alignment = Alignment(wrap_text=True, vertical="top")
ws3.column_dimensions["A"].width = 28
ws3.column_dimensions["B"].width = 90

wb.save(XLSX)
print("SAVED:", XLSX)

# ---------- CSV ----------
with open(CSV, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(HEADERS)
    for i, rule in enumerate(RULES, 1):
        w.writerow([i] + list(rule))
print("SAVED:", CSV)
print("rules:", len(RULES))