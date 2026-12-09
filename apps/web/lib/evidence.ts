// 把引擎 evidence 转成普通卖家能读懂的「证据小卡片」
export const FIELD_LABELS: Record<string, string> = {
  eu_rep_name: '欧盟负责人名称',
  eu_rep_address: '欧盟负责人地址',
  eu_rep_contact: '欧盟负责人联系方式',
  manufacturer_name: '制造商名称',
  manufacturer_address: '制造商地址',
  model_no: '产品型号',
  batch_no: '批次号',
  safety_contact: '安全联系渠道',
  recall_notice_url: '召回通知地址',
  technical_file: '技术文件',
  conformity_info: '符合性信息',
  eu_declaration_of_conformity: '欧盟符合性声明（DoC）',
  weee_registration_no: 'WEEE 注册号',
  battery_capacity: '电池容量',
  battery_voltage: '电池电压',
  battery_chemistry: '电池化学体系',
  battery_passport_qr: '电池护照二维码',
  battery_carbon_footprint: '电池碳足迹声明',
  lucid_registration_no: '德国 LUCID 注册号',
  epr_registration_no: 'EPR 注册号',
  battery_type: '电池类型',
  battery_count: '电池数量',
  battery_included: '是否随附电池',
  epr_contract: 'EPR 回收合同',
  epr_declaration: 'EPR 责任声明',
  rohs_declaration: 'RoHS 声明',
  rohs_test_report: 'RoHS 检测报告',
};

export const LOGO_LABELS: Record<string, string> = {
  ce_mark: 'CE 标志',
  weee_crossed_out_bin: 'WEEE 打叉带轮垃圾桶标志',
  battery_chemistry_symbol: '电池化学体系标识',
  battery_collection_bin: '电池分类收集标志',
  packaging_material_code: '包装材质标识',
  triman_logo: '法国 Triman 标志',
  italy_packaging_label: '意大利包装标签',
  energy_label: '能效标签',
};

export const CHECK_LABELS: Record<string, string> = {
  visible: '清晰可见',
  not_obscured: '无遮挡',
  not_blurred: '不模糊',
  white_background: '纯白底',
  no_text: '无文字水印',
  no_watermark: '无水印',
  product_ratio_ge_85: '产品占比 ≥85%',
  logo_authenticity: '标志真实性',
  no_excessive_editing: '无过度修图',
  matches_certificate: '与证书一致',
};

export interface EvidenceView {
  title: string;
  summary: string;
  chips: string[];
}

export function formatEvidence(finding: any): EvidenceView {
  const ev = finding?.evidence || {};
  const type = String(ev.type || 'rule_hit');
  switch (type) {
    case 'field_missing':
      return {
        title: '资料字段缺失',
        summary: '在商品资料、证书与后台信息中未找到以下必填字段：',
        chips: (ev.missing_fields || []).map((f: string) => FIELD_LABELS[f] || f),
      };
    case 'keyword_regex':
      return {
        title: '文案触发禁用表达',
        summary: '标题/五点/详情中命中了平台限制的宣传用语：',
        chips: (ev.matches || []).map((m: any) => m.snippet || m.pattern).slice(0, 3),
      };
    case 'keyword_missing':
      return {
        title: '说明书或页面缺少提示',
        summary: '应出现但当前未检出的关键词：',
        chips: (ev.missing_keywords || []).slice(0, 5),
      };
    case 'document_language':
      return {
        title: '语言不符合目标市场',
        summary: 'listing/说明书语言需要与销售目的国匹配：',
        chips: [`当前：${ev.language || '未提供'}`, ev.target_language ? `应为：${ev.target_language}` : ''],
      };
    case 'document_missing':
      return {
        title: '合规文件缺失',
        summary: '供应商资料中未找到以下文件：',
        chips: (ev.missing_documents || []).map((d: string) => FIELD_LABELS[d] || d),
      };
    case 'document_fields':
      return {
        title: '文件要素不完整',
        summary: `${FIELD_LABELS[ev.document] || ev.document || '文件'} 缺少以下要素：`,
        chips: (ev.missing_fields || []).map((f: string) => FIELD_LABELS[f] || f),
      };
    case 'document_consistency':
      return {
        title: '资料信息不一致',
        summary: '商品资料与证书/报告存在不一致：',
        chips: [
          `${FIELD_LABELS[ev.field_a] || ev.field_a}：${ev.value_a}`,
          `${FIELD_LABELS[ev.field_b] || ev.field_b}：${ev.value_b}`,
        ],
      };
    case 'image_logo':
      return {
        title: '图像标识缺失',
        summary: '图片中未检出应展示的合规标志：',
        chips: [LOGO_LABELS[ev.target] || ev.target || '目标标志'],
      };
    case 'image_logo_size':
      return {
        title: '标志尺寸不足',
        summary: 'CE 等标志高度需满足法规要求：',
        chips: [`当前 ${ev.height_mm}mm`, '要求 ≥5mm'],
      };
    case 'image_quality':
    case 'image_check':
      return {
        title: '图片规范问题',
        summary: '图片未通过以下检查：',
        chips: (ev.failed_checks || []).map((c: string) => CHECK_LABELS[c] || c),
      };
    case 'retrieval':
      return {
        title: '相似规则检索命中',
        summary: '根据文案与规则库的相似度，找到可能相关的规则：',
        chips: [`相似度 ${ev.score ?? 0}`, ...(ev.matched_terms || []).slice(0, 6)],
      };
    case 'selfcheck':
      return {
        title: 'SelfCheck 标签分析',
        summary: '轻量标签分流器已将该文案分流到以下风险标签：',
        chips: [ev.label || '风险标签', `置信度 ${ev.confidence ?? 0}`, ...(ev.related_rules || []).slice(0, 3)],
      };
    default:
      return {
        title: '规则命中',
        summary: '引擎检测到需要关注的问题。',
        chips: [type],
      };
  }
}