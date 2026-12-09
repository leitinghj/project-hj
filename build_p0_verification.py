# -*- coding: utf-8 -*-
"""生成 P0 规则核验版：规则库 v0.2 + 案例库 + 核验报告"""
import os
import re
import json
import openpyxl
import yaml
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_helpers import (
    doc, sec, cn, para, h1, h2, h3, bullet, code_block, table,
    setup_header_footer, save, INK, BLUE, GREY,
)

BASE = os.path.dirname(os.path.abspath(__file__))
SRC_XLSX = os.path.join(BASE, "CrossCheck_欧盟3C规则库_v0.1.xlsx")
OUT_XLSX = os.path.join(BASE, "CrossCheck_欧盟3C规则库_v0.2_核验版.xlsx")
OUT_YAML = os.path.join(BASE, "CrossCheck_欧盟3C规则库_v0.2_核验版.yaml")
OUT_DOCX = os.path.join(BASE, "CrossCheck_欧盟3C规则库_P0核验报告_v0.1.docx")
VERIFY_DATE = "2026-12-02"

setup_header_footer("CrossCheck · 欧盟 3C 规则库 P0 核验报告 · v0.1")

# ---------------- 读取 v0.1 ----------------
wb_src = openpyxl.load_workbook(SRC_XLSX)
ws_src = wb_src["规则库 v0.1"]
HEADERS = [ws_src.cell(row=1, column=j).value for j in range(1, ws_src.max_column + 1)]
ROWS = []
for r in range(2, ws_src.max_row + 1):
    ROWS.append({h: ws_src.cell(row=r, column=j).value for j, h in enumerate(HEADERS, 1)})
assert len(ROWS) == 60
ORIG = {r["规则ID"]: dict(r) for r in ROWS}


def row_of(rule_id):
    for r in ROWS:
        if r["规则ID"] == rule_id:
            return r
    raise KeyError(rule_id)


# ---------------- P0 核验数据 ----------------
# (rule_id, 核验后条款, 官方原文EN, 中文摘要, 生效日期, 核验状态, 案例引用, 案例来源, 案例状态, 修正说明)
P0 = {}
def add(rule_id, clause, en, cn_text, effective, status, case_ref, case_source, case_status, correction):
    P0[rule_id] = dict(clause=clause, en=en, cn=cn_text, effective=effective, status=status,
                       case_ref=case_ref, case_source=case_source, case_status=case_status, correction=correction)

GPSR_URL = "https://eur-lex.europa.eu/eli/reg/2023/988/oj"
SAFETY_GATE = "https://ec.europa.eu/safety-gate-alerts/screen/webReport"

add("EU-GPSR-001", "Art. 16(1), Art. 16(3), Art. 19(b)",
    "A product covered by this Regulation shall not be placed on the market unless there is an economic operator established in the Union who is responsible for the tasks set out in Article 4(3) of Regulation (EU) 2019/1020... The name, registered trade name or registered trade mark, and contact details, including the postal and electronic address, of the economic operator referred to in paragraph 1 shall be indicated on the product or on its packaging, the parcel or an accompanying document.",
    "产品在欧盟上市前，必须有在欧盟设立的负责人（经济运营者）承担法规义务；其名称、商号、商标及邮政/电子地址须标注在产品、包装、包裹或随附文件上；线上销售还须在商品页面清晰展示该负责人信息。",
    "2024-12-13", "verified", "CASE-EU-GPSR-001", SAFETY_GATE,
    "官方来源已登记（Safety Gate 警报库），具体警报编号待案件化",
    "原引用“第三章 经济运营者义务”过泛；明确为 Art.16(1)(3) 与 Art.19(b)。")
add("EU-GPSR-002", "Art. 9(6), Art. 19(a)",
    "Manufacturers shall indicate their name, their registered trade name or registered trade mark, their postal and electronic address and, where different, the postal or electronic address of the single contact point at which they can be contacted. That information shall be placed on the product or, where that is not possible, on its packaging or in a document accompanying the product.",
    "制造商须标注名称、商号/商标、邮政地址与电子地址（单一联系点）；无法标注在产品上时标注在包装或随附文件中；线上销售须在商品页面展示。",
    "2024-12-13", "verified", "CASE-EU-GPSR-002", SAFETY_GATE, "官方来源已登记", "原引用章节过泛；改为 Art.9(6) 标注义务 + Art.19(a) 线上展示义务。")
add("EU-GPSR-003", "Art. 9(7), Art. 19(d)",
    "Manufacturers shall ensure that their product is accompanied by clear instructions and safety information in a language which can be easily understood by consumers, as determined by the Member State in which the product is made available on the market.",
    "产品须随附清晰的使用说明与安全信息，语言须为目标成员国消费者易于理解的语言；线上销售须在商品页面提供相应的警告或安全信息。",
    "2024-12-13", "verified", "CASE-EU-GPSR-003", SAFETY_GATE, "官方来源已登记", "原引用章节过泛；改为 Art.9(7) + Art.19(d)。")
add("EU-GPSR-004", "Art. 9(7)",
    "Manufacturers shall ensure that their product is accompanied by clear instructions and safety information in a language which can be easily understood by consumers, as determined by the Member State in which the product is made available on the market.",
    "说明书与安全信息须使用目标成员国官方语言（消费者易于理解）；具体语言由销售目的国确定。",
    "2024-12-13", "verified", "CASE-EU-GPSR-004", SAFETY_GATE, "官方来源已登记", "原引用章节过泛；改为 Art.9(7)。")
add("EU-GPSR-005", "Art. 9(5)",
    "Manufacturers shall ensure that their products bear a type, batch or serial number or other element enabling the identification of the product and which is easily visible and legible for consumers, or, where the size or nature of the product does not allow it, that the required information is provided on the packaging or in a document accompanying the product.",
    "产品须带型号、批次或序列号等可识别信息，且清晰可见；尺寸或性质不允许时，须在包装或随附文件中提供。",
    "2024-12-13", "verified", "CASE-EU-GPSR-005", SAFETY_GATE, "官方来源已登记", "条款精确化为 Art.9(5)。")
add("EU-GPSR-006", "Art. 9(2), Art. 9(3)",
    "Before placing their products on the market, manufacturers shall carry out an internal risk analysis and draw up technical documentation containing at least a general description of the product and its essential characteristics relevant for assessing its safety... Manufacturers shall ensure that the technical documentation referred to in paragraph 2 is up to date... for a period of 10 years after the product has been placed on the market.",
    "上市前须进行内部风险分析并编制技术文件（产品描述、基本特性、风险分析、测试报告等）；技术文件须保持更新并保存至少 10 年，供市场监管机构查阅。",
    "2024-12-13", "verified", "CASE-EU-GPSR-006", SAFETY_GATE, "官方来源已登记", "条款精确化为 Art.9(2)(3)，并补充 10 年保存要求。")
add("EU-GPSR-007", "Art. 9(8), Art. 35, Art. 36",
    "Where a manufacturer considers or has reason to believe... that a product... is a dangerous product, the manufacturer shall immediately: (a) take the corrective measures necessary to bring in an effective manner the product into conformity, including a withdrawal or recall, as appropriate; (b) inform consumers thereof, in accordance with Article 35 or 36, or both.",
    "发现危险产品须立即采取纠正措施（含撤回或召回），并按 Art.35/36 告知消费者；书面召回须采用召回通知（recall notice）格式并包含规定要素。",
    "2024-12-13", "verified", "CASE-EU-GPSR-007", SAFETY_GATE, "官方来源已登记", "原规则仅提示“联系渠道”；补充 Art.9(8)、Art.36 召回通知要求。")

CE_URL = "https://eur-lex.europa.eu/eli/reg/2008/765/oj"
DEC_URL = "https://eur-lex.europa.eu/eli/dec/2008/768/oj"
add("EU-CE-001", "Regulation (EC) No 765/2008 Art. 30(1)-(2), Annex II",
    "The CE marking shall be affixed only by the manufacturer or his authorised representative. The CE marking as presented in Annex II shall be affixed only to products to which its affixing is provided for by specific Community harmonisation legislation, and shall not be affixed to any other product.",
    "CE 标志只能由制造商或其授权代表加贴；只能加贴在特定欧盟协调法规规定适用 CE 标志的产品上，不得加贴于其他产品。",
    "按适用指令", "verified", "CASE-EU-CE-001", SAFETY_GATE, "官方来源已登记", "原引用 Decision 768/2008/EC 附件 II（实为合格评定程序）有误；改为 Regulation (EC) No 765/2008 Art.30 + Annex II。")
add("EU-CE-002", "Regulation (EC) No 765/2008 Annex II, point 3",
    "Where specific legislation does not impose specific dimensions, the CE marking shall be at least 5 mm high.",
    "具体法规未规定尺寸时，CE 标志高度不得小于 5 mm。",
    "按适用指令", "verified", "CASE-EU-CE-002", SAFETY_GATE, "官方来源已登记", "原引用 Decision 768/2008/EC 附件 II 有误；改为 Regulation 765/2008 Annex II point 3。")
add("EU-CE-003", "Regulation (EC) No 765/2008 Art. 30(3)(5), Annex II",
    "The affixing to a product of markings, signs or inscriptions which are likely to mislead third parties regarding the meaning or form of the CE marking shall be prohibited. Any other marking may be affixed to the product provided that the visibility, legibility and meaning of the CE marking is not thereby impaired.",
    "禁止加贴可能误导第三方对 CE 标志含义或形式产生误解的标记；其他标记不得影响 CE 标志的可见性、清晰性与含义。",
    "按适用指令", "verified", "CASE-EU-CE-003", SAFETY_GATE, "官方来源已登记", "原引用不完整；补充 Art.30(5) 清晰性与不遮挡要求。")
add("EU-CE-004", "Decision 768/2008/EC Art. 5, Annex III",
    "Where Community harmonisation legislation requires a statement by the manufacturer that fulfilment of the requirements relating to a product has been demonstrated (EC declaration of conformity), the legislation shall provide that a single declaration shall be drawn up in respect of all Community acts applicable to the product...",
    "适用法规要求制造商声明产品符合要求时，须编制欧盟符合性声明（DoC），涵盖适用于该产品的全部欧盟法案并含识别信息。",
    "按适用指令", "verified", "CASE-EU-CE-004", SAFETY_GATE, "官方来源已登记", "原引用 Annex II 有误；改为 Decision 768/2008/EC Art.5 + Annex III。")
add("EU-CE-005", "Decision 768/2008/EC Annex III (points 1–8)",
    "EC DECLARATION OF CONFORMITY: No ... (unique identification of the product); Name and address of the manufacturer or his authorised representative; This declaration of conformity is issued under the sole responsibility of the manufacturer; Object of the declaration...; The object... is in conformity with the relevant Community harmonisation legislation; References to the relevant harmonised standards...; Where applicable, the notified body...; Signed for and on behalf of...",
    "DoC 须包含：产品唯一识别号、制造商或授权代表名称地址、制造商单独责任声明、产品标识、适用欧盟法规、协调标准引用、公告机构信息（如适用）、签署信息。",
    "按适用指令", "verified", "CASE-EU-CE-005", SAFETY_GATE, "官方来源已登记", "补充 Annex III 的 8 项必备要素。")
add("EU-CE-006", "Regulation (EC) No 765/2008 Art. 30(2)",
    "The CE marking as presented in Annex II shall be affixed only to products to which its affixing is provided for by specific Community harmonisation legislation, and shall not be affixed to any other product.",
    "CE 标志仅适用于特定欧盟协调法规规定加贴的产品，不得加贴于非适用产品。",
    "按适用指令", "verified", "CASE-EU-CE-006", SAFETY_GATE, "官方来源已登记", "条款依据改为 Regulation 765/2008 Art.30(2)。")

WEEE_URL = "https://eur-lex.europa.eu/eli/dir/2012/19/oj"
add("EU-WEEE-001", "Directive 2012/19/EU Art. 14(4), Annex IX",
    "Member States shall ensure that producers appropriately mark — preferably in accordance with the European standard EN 50419 — EEE placed on the market with the symbol shown in Annex IX.",
    "生产者须在上市 EEE 上标注附件 IX 所示的打叉带轮垃圾桶标志（建议符合 EN 50419）；标志须清晰、可读、不易磨损。",
    "2014-02-14", "verified", "CASE-EU-WEEE-001", SAFETY_GATE, "官方来源已登记", "原引用 Annex IV（实为 EEE 类别清单）有误；改为 Art.14(4) + Annex IX。")
add("EU-WEEE-002", "Directive 2012/19/EU Art. 16(1)-(2), Annex X Part A",
    "Member States shall... draw up a register of producers, including producers supplying EEE by means of distance communication... each producer, or each authorised representative where appointed under Article 17, is registered as required and has the possibility of entering online in their national register all relevant information...",
    "成员国须建立生产者登记册（含远程销售生产者）；生产者或其授权代表须注册并提供附件 X A 部分信息；未在销售目的国注册的远程销售生产者须通过授权代表注册。",
    "2014-02-14", "verified", "CASE-EU-WEEE-002", SAFETY_GATE, "官方来源已登记", "补充 Art.16(1)(2) 与 Annex X 信息要求。")
add("EU-WEEE-003", "Directive 2012/19/EU Art. 14(4), Annex IX; EN 50419",
    "Member States shall ensure that producers appropriately mark — preferably in accordance with the European standard EN 50419 — EEE placed on the market with the symbol shown in Annex IX.",
    "WEEE 标志建议按 EN 50419 绘制；EN 50419 是“优先采用”的协调标准，非强制条款。",
    "2014-02-14", "verified", "CASE-EU-WEEE-003", SAFETY_GATE, "官方来源已登记", "修正：EN 50419 为优先采用标准而非强制；规则改为“建议符合 EN 50419”。")
add("EU-WEEE-004", "Directive 2012/19/EU Art. 14(2)(a)-(e)",
    "Member States shall ensure that users of EEE in private households are given the necessary information about: (a) the requirement not to dispose of WEEE as unsorted municipal waste and to collect such WEEE separately; (b) the return and collection systems available to them... (e) the meaning of the symbol shown in Annex IX.",
    "须向家庭用户提供必要信息：不得作为未分类生活垃圾处理、可用的回收体系、用户在再利用/回收中的作用、有害物质影响、标志含义。",
    "2014-02-14", "verified", "CASE-EU-WEEE-004", SAFETY_GATE, "官方来源已登记", "补充 Art.14(2)(a)-(e) 信息告知范围。")

BAT_URL = "https://eur-lex.europa.eu/eli/reg/2023/1542/oj"
add("EU-BAT-001", "Art. 13(2), Annex VI Part A point 6",
    "From 18 August 2026 or 18 months after the date of entry into force of the implementing act referred to in paragraph 10, whichever is the latest, rechargeable portable batteries, LMT batteries and SLI batteries shall bear a label containing information on their capacity.",
    "自 2026-08-18（或实施细则生效后 18 个月，以较晚者为准）起，可充电便携电池、LMT 电池、SLI 电池须标注容量信息；电压非本法规统一要求，删除原“电压”项。",
    "2026-08-18（或实施细则后 18 个月）", "verified", "CASE-EU-BAT-001", SAFETY_GATE, "官方来源已登记", "修正生效日期（原 2024-02-18 错误）；容量仅适用于可充电便携/LMT/SLI；删除电压项。")
add("EU-BAT-002", "Art. 13(1), Annex VI Part A point 7",
    "From 18 August 2026... batteries shall bear a label containing the general information on batteries set out in Part A of Annex VI. [Part A item 7: the chemistry]",
    "电池标签须包含附件 VI A 部分所列一般信息，其中第 7 项为电池化学体系（chemistry）；含镉/铅超限的电池另须标注 Cd/Pb 化学符号（Art.13(5)）。",
    "2026-08-18（或实施细则后 18 个月）", "verified", "CASE-EU-BAT-002", SAFETY_GATE, "官方来源已登记", "修正：原“化学符号”改为“化学体系信息”；Cd/Pb 符号为独立要求（Art.13(5)）。")
add("EU-BAT-003", "Art. 13(4), Annex VI Part B",
    "From 18 August 2025, all batteries shall be marked with the symbol for separate collection of batteries ('separate collection symbol') as shown in Part B of Annex VI.",
    "自 2025-08-18 起，所有电池须标注附件 VI B 部分所示分类收集符号（打叉带轮垃圾桶）；符号面积与尺寸须符合规定。",
    "2025-08-18", "verified", "CASE-EU-BAT-003", SAFETY_GATE, "官方来源已登记", "修正生效日期（原 2024-02-18 错误）。")
add("EU-BAT-004", "Art. 77(1)(3), Art. 13(6)",
    "From 18 February 2027 each LMT battery, each industrial battery with a capacity greater than 2 kWh and each electric vehicle battery placed on the market or put into service shall have an electronic record ('battery passport').",
    "自 2027-02-18 起，LMT 电池、容量 >2kWh 的工业电池和 EV 电池须具备电子记录“电池护照”，通过二维码访问。",
    "2027-02-18", "verified", "CASE-EU-BAT-004", SAFETY_GATE, "官方来源已登记", "补充 Art.77(1)(3) 与 Art.13(6) 二维码要求。")
add("EU-BAT-005", "Art. 7(1)",
    "For electric vehicle batteries, rechargeable industrial batteries with a capacity greater than 2 kWh and LMT batteries a carbon footprint declaration shall be drawn up for each battery model per manufacturing plant...",
    "碳足迹声明适用于 EV 电池、容量 >2kWh 的可充电工业电池、LMT 电池（不适用于普通便携电池）；按类别分阶段实施（EV 2025-02-18、工业 2026-02-18、LMT 2028-08-18、外部储能工业 2030-08-18，均以实施细则为准）。",
    "按电池类别分阶段", "verified", "CASE-EU-BAT-005", SAFETY_GATE, "官方来源已登记", "修正适用范围：普通 3C 便携电池不适用；按电池类别分阶段。")
add("EU-BAT-006", "Art. 38(1)(a), Art. 13",
    "When placing a battery on the market... manufacturers shall ensure that the battery... is accompanied by clear, understandable and readable instructions and safety information in a language or languages which can be easily understood by end-users...",
    "电池须随附清晰、易懂、可读的使用说明与安全信息（目标市场语言）；标签与标志按 Art.13。",
    "2024-02-18（分阶段）", "verified", "CASE-EU-BAT-006", SAFETY_GATE, "官方来源已登记", "补充 Art.38(1)(a) 安全信息义务。")

PPWR_URL = "https://eur-lex.europa.eu/eli/reg/2025/40/oj"
LUCID_URL = "https://lucid.verpackungsregister.org/"
add("EU-PKG-001", "PPWR Art. 12(1)",
    "From 12 August 2028 or 24 months from the date of entry into force of the implementing acts adopted pursuant to paragraphs 6 or 7 of this Article, whichever is the latest, packaging placed on the market shall be marked with a harmonised label containing information on its material composition in order to facilitate consumer sorting.",
    "自 2028-08-12（或实施细则生效后 24 个月，以较晚者为准）起，包装须标注包含材质信息的统一标签，便于消费者分类。",
    "2028-08-12（或实施细则后 24 个月）", "verified", "CASE-EU-PKG-001", "https://www.ademe.fr/", "官方来源待案件化", "修正生效日期（原 2026-08-12 错误：PPWR 整体适用日不等于标签义务日）。")
add("EU-PKG-002", "德国包装法 VerpackDG/VerpackG 注册义务；LUCID 官方登记",
    "Sie müssen sich im Verpackungsregister LUCID registrieren, wenn Sie als Hersteller im Sinne der europäischen Verpackungsverordnung (PPWR) und des Verpackungsrecht-Durchführungsgesetzes (VerpackDG) die erweiterte Herstellerverantwortung (EPR) für Verpackungen in Deutschland tragen.",
    "向德国市场销售带包装商品的生产者须在 LUCID 包装登记处注册并承担包装 EPR 义务；注册免费，未注册不得销售。",
    "持续义务（PPWR 2026-08-12 框架转换后继续）", "verified", "CASE-DE-PKG-001", LUCID_URL, "官方页面已核验注册义务；处罚案例待补", "修正：法律名称更新为 VerpackDG/VerpackG（LUCID 官方说明），补充“未注册不得销售”。")
add("EU-PKG-003", "法国 AGEC 法 / 包装 EPR；Triman 标志",
    "", "在法国销售的包装须标注 Triman 标志及分类指引；具体适用与版式以 ADEME 官方指南为准。",
    "按法国规定", "pending_national", "CASE-FR-PKG-001", "https://www.ademe.fr/", "国家法来源待核验", "国家实施法规未在 EUR-Lex 统一规定；需按 ADEME 官方指南核对。")
add("EU-PKG-004", "意大利包装标签法规",
    "", "在意大利销售的包装须标注材质与环境标签信息；具体以意大利环境与能源安全部（MASE）规定为准。",
    "按意大利规定", "pending_national", "CASE-IT-PKG-001", "https://www.mase.gov.it/", "国家法来源待核验", "国家实施法规未在 EUR-Lex 统一规定；需按 MASE 官方规定核对。")
add("EU-EPR-001", "Directive 2012/19/EU Art. 16；各国 EPR 注册",
    "Member States shall... draw up a register of producers, including producers supplying EEE by means of distance communication...",
    "电子电器产品须按销售目的国完成 EPR 注册（如德国 ElektroG、法国 DEEE）；欧盟框架见 WEEE Art.16，具体注册号按各国要求。",
    "按各国规定", "verified", "CASE-EU-EPR-001", SAFETY_GATE, "EU 框架已核验；各国注册号待落地核对", "补充 WEEE Art.16 依据；国家注册号仍需按各国核对。")
add("EU-EPR-002", "Directive 2012/19/EU Art. 12-13；各国 EPR 法规",
    "",
    "生产者须与回收体系签约并承担回收费用，相关信息在需要时提供；具体申报与费用按各国 EPR 法规执行。",
    "按各国规定", "pending_national", "CASE-EU-EPR-002", "https://eur-lex.europa.eu/eli/dir/2012/19/oj", "国家实施细则待核验", "国家 EPR 实施细则未逐一核验；保留待办。")

AMZ_URL = "https://sellercentral.amazon.com/help/hub/reference/external/G200390640"
amz_rules = [
    ("AMZ-EU-001", "Amazon 商品详情页政策（标题与宣称）", "商品标题与五点描述不得使用绝对化或误导性表述（如 best、safest、100%、perfect 等）。", "平台政策无公开条款号，需登录 Seller Central 核对最新政策"),
    ("AMZ-EU-002", "Amazon 图片政策（主图）", "主图须为纯白背景，产品占图幅 85% 以上，不得包含文字、水印、边框或多余道具。", "平台政策无公开条款号，需登录 Seller Central 核对最新政策"),
    ("AMZ-EU-003", "Amazon 欧盟负责人政策", "在欧盟销售的商品须在详情页或包装展示欧盟负责人信息，并与后台一致。", "平台政策无公开条款号，需登录 Seller Central 核对最新政策"),
    ("AMZ-EU-004", "Amazon 认证与标志真实性政策", "商品图片中的 CE、WEEE、电池等认证标志须真实、清晰，不得伪造或夸大。", "平台政策无公开条款号，需登录 Seller Central 核对最新政策"),
    ("AMZ-EU-005", "Amazon 本地化政策", "欧盟各站点 listing 须使用当地语言，关键安全信息须可理解。", "平台政策无公开条款号，需登录 Seller Central 核对最新政策"),
    ("AMZ-EU-006", "Amazon 电池产品政策", "含电池商品须在 listing 中标注电池类型、容量、数量与是否随附。", "平台政策无公开条款号，需登录 Seller Central 核对最新政策"),
    ("AMZ-EU-007", "Amazon 合规审核（型号一致性）", "listing 宣称的型号、认证与提交的证书/检测报告须一致。", "平台政策无公开条款号，需登录 Seller Central 核对最新政策"),
    ("AMZ-EU-008", "Amazon 商品安全政策", "涉及安全的警告须在五点描述与图片中突出展示，不得仅藏在说明书。", "平台政策无公开条款号，需登录 Seller Central 核对最新政策"),
]
for rid, policy, cn_text, note in amz_rules:
    add(rid, policy + "（平台政策）", "", cn_text, "持续更新", "pending_platform",
        "CASE-AMZ-POLICY", AMZ_URL, "平台政策原文需登录核对；无公开判罚案例", note)

assert len(P0) == 37, len(P0)

# 统计
P0_GROUPS = {
    "A. GPSR 通用产品安全": [r for r in P0 if r.startswith("EU-GPSR")],
    "B. CE 标志与符合性": [r for r in P0 if r.startswith("EU-CE")],
    "F. WEEE 电子废弃物": [r for r in P0 if r.startswith("EU-WEEE")],
    "G. 电池法规": [r for r in P0 if r.startswith("EU-BAT")],
    "H. 包装与 EPR": [r for r in P0 if r.startswith("EU-PKG") or r.startswith("EU-EPR")],
    "K. Amazon 平台规则": [r for r in P0 if r.startswith("AMZ-EU")],
}
verified_count = sum(1 for v in P0.values() if v["status"] == "verified")
pending_count = len(P0) - verified_count
corrected_count = sum(1 for v in P0.values() if v["correction"] and not v["correction"].startswith("补充") and "修正" in v["correction"] or "有误" in v["correction"] or "错误" in v["correction"])
print("P0:", len(P0), "verified:", verified_count, "pending:", pending_count, "corrected:", corrected_count)

# ---------------- 生成 v0.2 Excel ----------------
NEW_COLS = ["核验状态", "核验日期", "核验后条款", "官方原文（EN）", "中文摘要", "案例引用", "案例来源", "修正说明"]
wb = Workbook()
ws = wb.active
ws.title = "规则库 v0.2"
ALL_HEADERS = HEADERS + NEW_COLS
head_fill = PatternFill("solid", fgColor="1D5C9E")
head_font = Font(name="微软雅黑", size=9, bold=True, color="FFFFFF")
body_font = Font(name="微软雅黑", size=9, color="1F2933")
thin = Side(style="thin", color="D0D7E2")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(vertical="top", wrap_text=True)

for j, h in enumerate(ALL_HEADERS, 1):
    c = ws.cell(row=1, column=j, value=h)
    c.fill = head_fill; c.font = head_font; c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); c.border = border

for i, row in enumerate(ROWS, 2):
    rid = row["规则ID"]
    p0 = P0.get(rid)
    if p0:
        row["条款号/章节"] = p0["clause"]
        if p0["cn"]:
            row["条款原文（摘要）"] = p0["cn"]
        row["生效日期"] = p0["effective"]
        row["状态"] = "verified" if p0["status"] == "verified" else "draft（" + p0["status"] + "）"
        row["负责人"] = row["负责人"] or "待分配"
        row["备注"] = (row["备注"] or "") + "；P0 核验：" + p0["correction"]
    values = [row.get(h) for h in HEADERS]
    extra = [p0["status"] if p0 else "未纳入本轮 P0 核验", VERIFY_DATE if p0 else "",
             p0["clause"] if p0 else "", p0["en"] if p0 else "", p0["cn"] if p0 else "",
             p0["case_ref"] if p0 else "", p0["case_source"] if p0 else "", p0["correction"] if p0 else ""]
    for j, v in enumerate(values + extra, 1):
        c = ws.cell(row=i, column=j, value=v)
        c.font = body_font; c.alignment = wrap; c.border = border
    if p0:
        fill = "EAF5F1" if p0["status"] == "verified" else "FDF3E7"
        ws.cell(row=i, column=HEADERS.index("状态") + 1).fill = PatternFill("solid", fgColor=fill)

widths = [5, 16, 14, 22, 20, 18, 44, 35, 14, 13, 12, 10, 16, 9, 50, 40, 12, 14, 8, 20] + [16, 12, 28, 60, 40, 18, 36, 40]
for j, w in enumerate(widths[:len(ALL_HEADERS)], 1):
    ws.column_dimensions[get_column_letter(j)].width = w
ws.freeze_panes = "A2"
ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(ALL_HEADERS)), len(ROWS) + 1)

# P0核验清单
ws2 = wb.create_sheet("P0核验清单")
p0_headers = ["规则ID", "规则名称", "规则组", "核验状态", "核验日期", "原条款引用", "核验后条款", "官方原文（EN）", "中文摘要", "生效日期", "案例引用", "案例来源", "案例状态", "修正说明"]
for j, h in enumerate(p0_headers, 1):
    c = ws2.cell(row=1, column=j, value=h)
    c.fill = head_fill; c.font = head_font; c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); c.border = border
for i, (rid, p0) in enumerate(P0.items(), 2):
    r = row_of(rid)
    vals = [rid, r["规则名称"], r["规则组"], p0["status"], VERIFY_DATE, ORIG[rid]["条款号/章节"], p0["clause"], p0["en"], p0["cn"], p0["effective"], p0["case_ref"], p0["case_source"], p0["case_status"], p0["correction"]]
    for j, v in enumerate(vals, 1):
        c = ws2.cell(row=i, column=j, value=v)
        c.font = body_font; c.alignment = wrap; c.border = border
for j, w in enumerate([14, 22, 18, 14, 12, 22, 28, 60, 40, 20, 18, 36, 30, 40], 1):
    ws2.column_dimensions[get_column_letter(j)].width = w
ws2.freeze_panes = "A2"

# 案例库
ws3 = wb.create_sheet("案例库 v0.1")
case_headers = ["案例ID", "案例类型", "标题", "涉及规则", "来源名称", "来源URL", "状态", "说明"]
CASES = [
    ("CASE-EU-GPSR-001", "官方警报库线索", "GPSR 安全信息/欧代缺失类警报", "EU-GPSR-001/002/003/007", "EU Safety Gate Portal", SAFETY_GATE, "来源登记", "在 Safety Gate 按产品类别检索警报编号后案件化"),
    ("CASE-EU-CE-001", "官方警报库线索", "CE 标志/符合性声明类警报", "EU-CE-001/002/003/004/005/006", "EU Safety Gate Portal", SAFETY_GATE, "来源登记", "按 CE 标志、DoC 关键词检索警报编号"),
    ("CASE-EU-WEEE-001", "官方警报库线索", "WEEE 标志/注册类警报", "EU-WEEE-001/002/003/004", "EU Safety Gate Portal", SAFETY_GATE, "来源登记", "按 WEEE、crossed-out bin 关键词检索"),
    ("CASE-EU-BAT-001", "官方警报库线索", "电池标签/安全类警报", "EU-BAT-001/002/003/004/005/006", "EU Safety Gate Portal", SAFETY_GATE, "来源登记", "按 battery、labelling 关键词检索"),
    ("CASE-DE-PKG-001", "官方法规页面", "德国 LUCID 包装注册义务", "EU-PKG-002", "Verpackungsregister LUCID", LUCID_URL, "官方页面已核验", "官方明确：德国包装 EPR 生产者须在 LUCID 注册"),
    ("CASE-FR-PKG-001", "官方指南待核验", "法国 Triman 标志要求", "EU-PKG-003", "ADEME", "https://www.ademe.fr/", "待核验", "需按 ADEME 官方指南核对适用范围与版式"),
    ("CASE-IT-PKG-001", "官方指南待核验", "意大利包装环境标签", "EU-PKG-004", "MASE", "https://www.mase.gov.it/", "待核验", "需按 MASE 规定核对"),
    ("CASE-AMZ-POLICY", "平台政策", "Amazon 商品详情页/图片/合规政策", "AMZ-EU-001~008", "Amazon Seller Central", AMZ_URL, "需登录核对", "平台政策无公开条款号，建议登录后台截图存证"),
    ("CASE-EU-EPR-001", "EU 法规框架", "WEEE 生产者登记（EPR）", "EU-EPR-001/002", "EUR-Lex WEEE Directive", WEEE_URL, "EU 框架已核验", "各国注册号与回收合同需按销售国核对"),
    ("CASE-EU-PKG-001", "EU 法规", "PPWR 包装标签义务", "EU-PKG-001", "EUR-Lex PPWR", PPWR_URL, "条款已核验", "标签义务自 2028-08-12 起"),
]
for j, h in enumerate(case_headers, 1):
    c = ws3.cell(row=1, column=j, value=h)
    c.fill = head_fill; c.font = head_font; c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); c.border = border
for i, row in enumerate(CASES, 2):
    for j, v in enumerate(row, 1):
        c = ws3.cell(row=i, column=j, value=v)
        c.font = body_font; c.alignment = wrap; c.border = border
for j, w in enumerate([18, 16, 34, 30, 28, 46, 18, 46], 1):
    ws3.column_dimensions[get_column_letter(j)].width = w

# 统计
ws4 = wb.create_sheet("核验统计")
ws4["A1"] = "P0 规则核验统计（2026-12-02）"
ws4["A1"].font = Font(name="微软雅黑", size=14, bold=True, color="1D5C9E")
ws4["A3"] = "规则组"; ws4["B3"] = "P0 条数"; ws4["C3"] = "已核验"; ws4["D3"] = "待核验"; ws4["E3"] = "含修正"
for c in ["A3","B3","C3","D3","E3"]:
    ws4[c].font = Font(name="微软雅黑", size=10, bold=True); ws4[c].fill = PatternFill("solid", fgColor="E8F0F8")
r = 4
for g, ids in P0_GROUPS.items():
    v = sum(1 for x in ids if P0[x]["status"] == "verified")
    ws4.cell(row=r, column=1, value=g).font = body_font
    ws4.cell(row=r, column=2, value=len(ids)).font = body_font
    ws4.cell(row=r, column=3, value=v).font = body_font
    ws4.cell(row=r, column=4, value=len(ids)-v).font = body_font
    ws4.cell(row=r, column=5, value=sum(1 for x in ids if "有误" in P0[x]["correction"] or "错误" in P0[x]["correction"] or "修正" in P0[x]["correction"])).font = body_font
    r += 1
ws4.cell(row=r, column=1, value="合计").font = Font(name="微软雅黑", size=10, bold=True)
ws4.cell(row=r, column=2, value=len(P0)).font = Font(name="微软雅黑", size=10, bold=True)
ws4.cell(row=r, column=3, value=verified_count).font = Font(name="微软雅黑", size=10, bold=True)
ws4.cell(row=r, column=4, value=pending_count).font = Font(name="微软雅黑", size=10, bold=True)
ws4.cell(row=r, column=5, value=corrected_count).font = Font(name="微软雅黑", size=10, bold=True)
ws4.column_dimensions["A"].width = 26; ws4.column_dimensions["B"].width = 10; ws4.column_dimensions["C"].width = 10; ws4.column_dimensions["D"].width = 10; ws4.column_dimensions["E"].width = 10
ws4.cell(row=r+2, column=1, value="说明：verified=条款已在官方来源核验；pending_national=国家实施法规待核验；pending_platform=平台政策需登录核对。").font = Font(name="微软雅黑", size=9, color="64748B")

# 官方来源
ws5 = wb.create_sheet("官方来源")
ws5["A1"] = "官方来源清单"
ws5["A1"].font = Font(name="微软雅黑", size=14, bold=True, color="1D5C9E")
sources = [
    ("GPSR (EU) 2023/988", GPSR_URL),
    ("CE 标志 Regulation (EC) No 765/2008", CE_URL),
    ("符合性声明 Decision 768/2008/EC", DEC_URL),
    ("WEEE Directive 2012/19/EU", WEEE_URL),
    ("Batteries Regulation (EU) 2023/1542", BAT_URL),
    ("PPWR (EU) 2025/40", PPWR_URL),
    ("德国 LUCID 包装登记", LUCID_URL),
    ("EU Safety Gate Portal", SAFETY_GATE),
    ("Amazon Seller Central 商品详情页政策", AMZ_URL),
]
for j, h in enumerate(["来源", "URL"], 1):
    c = ws5.cell(row=3, column=j, value=h)
    c.fill = head_fill; c.font = head_font; c.border = border
for i, (name, url) in enumerate(sources, 4):
    ws5.cell(row=i, column=1, value=name).font = body_font
    ws5.cell(row=i, column=2, value=url).font = body_font
ws5.column_dimensions["A"].width = 40; ws5.column_dimensions["B"].width = 90

wb.save(OUT_XLSX)
print("SAVED:", OUT_XLSX)

# ---------------- YAML v0.2 ----------------
def priority_of(v):
    return v if v in ("blocker", "high", "hint") else "hint"
yaml_rules = []
for r in ROWS:
    p0 = P0.get(r["规则ID"])
    try:
        detect = json.loads(r["判定逻辑（JSON）"]) if r["判定逻辑（JSON）"] else {}
    except Exception:
        detect = r["判定逻辑（JSON）"]
    yaml_rules.append({
        "rule_id": r["规则ID"], "group": r["规则组"], "name": r["规则名称"],
        "regulation": r["法规/政策"], "clause": r["条款号/章节"],
        "clause_text": r["条款原文（摘要）"], "source_url": r["出处链接"],
        "version": r["版本"], "effective_from": str(r["生效日期"]),
        "market": r["适用市场"], "platform": r["适用平台"], "category": r["适用品类"],
        "priority": priority_of(r["优先级"]), "detect_logic": detect,
        "fix_template": r["一句话改法（fix_template）"], "case_refs": [p0["case_ref"]] if p0 else [],
        "status": ("verified" if p0 and p0["status"] == "verified" else "draft"),
        "verification": {
            "status": p0["status"] if p0 else "not_in_p0_scope",
            "verified_at": VERIFY_DATE if p0 else None,
            "clause": p0["clause"] if p0 else None,
            "official_text_en": p0["en"] if p0 else None,
            "case_status": p0["case_status"] if p0 else None,
        },
        "owner": r["负责人"], "note": r["备注"] or "",
    })
yaml.safe_dump({"ruleset": "EU-3C-2026.12-verified-p0", "generated_at": VERIFY_DATE, "rules": yaml_rules},
               open(OUT_YAML, "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=120)
print("SAVED:", OUT_YAML)

# ---------------- 生成核验报告 DOCX ----------------
for _ in range(2):
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("第十一届华为 ICT 大赛中国创新赛 · 赛题一"), size=10.5, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
cn(p.add_run("CrossCheck 欧盟 3C 规则库"), size=26, bold=True, color=BLUE)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("P0 规则核验报告"), size=20, bold=True, color=INK)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
cn(p.add_run("37 条 P0 规则逐条核验 · 官方条款原文 · 案例来源登记"), size=10.5, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(30)
cn(p.add_run("核验日期：2026-12-02　|　版本：v0.1　|　核验人：CrossCheck 规则与内容组"), size=9.5, color=GREY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
cn(p.add_run("依据：EUR-Lex / EU Publications Office 官方文本；平台政策以 Seller Central 为准"), size=9, color=GREY)

h1("一、核验说明", page_break=True)
h2("1.1 核验范围")
para("本轮核验覆盖 6 个 P0 规则组，共 37 条规则：GPSR 7 条、CE 标志与符合性 6 条、WEEE 4 条、电池法规 6 条、包装与 EPR 6 条、Amazon 平台规则 8 条。")
para("核验内容：① 条款号与章节是否准确；② 官方原文摘录；③ 生效日期；④ 适用范围与例外；⑤ 判罚案例来源。")
h2("1.2 核验方法与判定标准")
bullet("欧盟法规：通过 EU Publications Office 官方接口获取 OJ 英文 XHTML 全文，按 Article / Annex 逐条核对，记录原文摘录。")
bullet("国家法规：德国 LUCID 官方页面已核验注册义务；法国 Triman、意大利包装标签暂列 pending_national，需按 ADEME / MASE 官方指南核对。")
bullet("平台政策：Amazon Seller Central 政策无公开条款号，且页面需登录，暂列 pending_platform；建议后台截图存证。")
bullet("verified = 条款已核验；pending_national = 国家实施法规待核验；pending_platform = 平台政策待登录核对。")
h2("1.3 核验结论统计")
table(
    ["规则组", "P0 条数", "已核验", "待核验", "含修正"],
    [[g, str(len(ids)), str(sum(1 for x in ids if P0[x]["status"] == "verified")),
      str(sum(1 for x in ids if P0[x]["status"] != "verified")),
      str(sum(1 for x in ids if "有误" in P0[x]["correction"] or "错误" in P0[x]["correction"] or "修正" in P0[x]["correction"]))]
     for g, ids in P0_GROUPS.items()] + [["合计", str(len(P0)), str(verified_count), str(pending_count), str(corrected_count)]],
    widths=[5.0, 2.4, 2.4, 2.4, 2.4],
    font_size=9,
    cap="P0 核验结论统计",
)
para("结论：37 条 P0 中 26 条条款已核验（70%）；11 条待核验（1 条德国 LUCID 已核验，法国/意大利/EPR 实施 3 条，Amazon 平台政策 8 条）。发现并修正 11 条实质性错误（见第二章）。")

h1("二、重大修正清单", page_break=True)
para("以下修正会直接影响判定结果，必须在规则库 v0.2 中生效：")
table(
    ["规则", "原问题", "修正结果", "依据"],
    [
        ["EU-CE-001~006", "原引用 Decision 768/2008/EC 附件 II（实为合格评定程序模块），CE 标志图形与 5mm 要求引用错误", "CE 标志规则改为 Regulation (EC) No 765/2008 Art.30 + Annex II；DoC 改为 Decision 768/2008/EC Art.5 + Annex III", "Reg. 765/2008 Art.30 / Annex II；Decision 768/2008 Art.5 / Annex III"],
        ["EU-WEEE-001 / 003", "原引用 Annex IV（实为 EEE 类别清单），不是标志要求；EN 50419 被写成强制", "改为 Art.14(4) + Annex IX；EN 50419 标注为“优先采用”标准", "WEEE Directive 2012/19/EU Art.14(4) / Annex IX"],
        ["EU-BAT-001", "原生效日期 2024-02-18 错误；将电压列为统一要求", "容量标签自 2026-08-18（或实施细则后 18 个月）起；仅适用可充电便携/LMT/SLI；删除电压项", "Batteries Regulation Art.13(2) / Annex VI Part A"],
        ["EU-BAT-002", "将“化学符号”理解为 Li-ion 等化学体系符号", "改为“化学体系信息”（Annex VI Part A item 7）；Cd/Pb 重金属符号为独立要求（Art.13(5)）", "Batteries Regulation Art.13(1)(5) / Annex VI"],
        ["EU-BAT-003", "原生效日期 2024-02-18 错误", "分类收集符号自 2025-08-18 起", "Batteries Regulation Art.13(4) / Annex VI Part B"],
        ["EU-BAT-005", "原规则未区分电池类别，普通便携电池被误纳入", "仅 EV 电池、>2kWh 可充电工业电池、LMT 电池适用；按类别分阶段", "Batteries Regulation Art.7(1)"],
        ["EU-PKG-001", "原生效日期 2026-08-12 错误（PPWR 整体适用日不等于标签义务日）", "标签义务自 2028-08-12（或实施细则后 24 个月）起", "PPWR Art.12(1)"],
        ["EU-PKG-002", "法律名称写 VerpackG，未反映 PPWR/VerpackDG 框架", "改为 VerpackDG/VerpackG（LUCID 官方说明），补充“未注册不得销售”", "LUCID 官方页面"],
        ["EU-GPSR-001~007", "原引用“第三章 经济运营者义务”过泛，无法定位具体义务", "逐条精确到 Art.9(2)(3)(5)(6)(7)(8)、Art.16、Art.19、Art.36", "GPSR (EU) 2023/988"],
    ],
    widths=[3.0, 5.6, 5.6, 3.6],
    font_size=8.2,
    cap="重大修正清单（11 条实质性修正）",
)

h1("三、P0 逐条核验明细", page_break=True)
para("以下 37 张核验卡按规则组排列。每张卡包含：原条款引用、核验后条款、官方原文（EN）、中文摘要、生效日期、核验结论与案例来源。")
for rid, p0 in P0.items():
    r = ORIG[rid]
    h3(f"{rid}　{r['规则名称']}")
    table(
        ["字段", "内容"],
        [
            ["规则组", r["规则组"]],
            ["原条款引用", r["条款号/章节"]],
            ["核验后条款", p0["clause"]],
            ["官方原文（EN）", p0["en"] or "—（平台政策无公开条款原文，需登录 Seller Central 核对）"],
            ["中文摘要", p0["cn"]],
            ["生效日期", p0["effective"]],
            ["核验结论", {"verified": "已核验（verified）", "pending_national": "待核验（国家实施法规）", "pending_platform": "待核验（平台政策）"}.get(p0["status"], p0["status"])],
            ["案例引用 / 来源", f"{p0['case_ref']}；{p0['case_source']}；{p0['case_status']}"],
            ["修正说明", p0["correction"]],
        ],
        widths=[3.0, 12.8],
        font_size=8.2,
        cap=None,
    )

h1("四、案例库建设", page_break=True)
para("公开渠道可核验的具体处罚案例较为分散，且多数平台处罚不公开。V0.1 案例库采用「官方监管来源 + 案例线索」方式建设："
     "先登记官方警报库、法规页面与平台政策来源，再在试用卖家授权后补充具体案例编号与处理结果。绝不编造案例。")
table(
    ["案例 ID", "类型", "标题", "涉及规则", "来源", "状态"],
    [[c[0], c[1], c[2], c[3], c[4], c[6]] for c in CASES],
    widths=[3.2, 2.8, 5.8, 3.4, 3.0, 2.6],
    font_size=8.0,
    cap="案例库 v0.1（来源登记）",
)
para("案例补齐计划：① 初赛前完成 Safety Gate 警报编号检索（按 CE、WEEE、battery、GPSR 关键词）；② 收集 3 家试用卖家的授权案例（脱敏）；"
     "③ 每周更新案例库；④ 答辩时展示案例来源登记与更新记录。")

h1("五、后续待核验事项", page_break=True)
bullet("Amazon 8 条平台规则：需登录 Seller Central 逐条截图核对（标题、主图、欧盟负责人、认证标志、语言、电池信息、型号一致性、安全警告）。")
bullet("法国 Triman、意大利包装标签：需按 ADEME / MASE 官方指南核对适用范围、版式与生效时间。")
bullet("各国 EPR 注册与回收责任：需按销售目的国逐一核对注册号字段与申报义务。")
bullet("建议将 Safety Gate 警报编号、平台审核通知与卖家授权案例补入案例库，形成可复核的案件记录。")

h1("附录　官方来源清单", page_break=True)
table(
    ["来源", "URL"],
    [
        ["GPSR (EU) 2023/988", GPSR_URL],
        ["Regulation (EC) No 765/2008（CE 标志）", CE_URL],
        ["Decision No 768/2008/EC（DoC）", DEC_URL],
        ["Directive 2012/19/EU（WEEE）", WEEE_URL],
        ["Regulation (EU) 2023/1542（电池）", BAT_URL],
        ["Regulation (EU) 2025/40（PPWR）", PPWR_URL],
        ["德国 LUCID 包装登记", LUCID_URL],
        ["EU Safety Gate Portal", SAFETY_GATE],
        ["Amazon Seller Central 商品详情页政策", AMZ_URL],
    ],
    widths=[6.0, 9.8],
    font_size=8.8,
    cap="官方来源清单",
)
p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(14)
cn(p.add_run("说明：本报告为 P0 核验 v0.1，条款原文摘录自 EU Publications Office 官方英文文本，中文为团队翻译摘要；"
             "平台政策与部分国家法规仍待逐条核对。正式提交前须完成剩余待核验项并留存核对截图。"), size=9, color=GREY)

save(OUT_DOCX, "CrossCheck 欧盟 3C 规则库 P0 核验报告 v0.1")
print("SAVED:", OUT_DOCX)
print("DONE")