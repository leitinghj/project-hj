// 产品类型 / 目标市场 / 平台目录：让 Demo 的选项与规则覆盖范围可维护
export const PRODUCT_TYPES = [
  { code: '3C_ACCESSORY', name: '3C 电子配件', aliases: ['3C 电子配件', '3C电子配件'], coverage: '欧盟 60 条规则已覆盖', example: '充电器、数据线、耳机、智能配件' },
  { code: 'TOY', name: '玩具', aliases: ['玩具'], coverage: '规则包规划中', example: '儿童玩具、益智玩具、电动玩具' },
  { code: 'COSMETIC', name: '化妆品', aliases: ['化妆品', '美妆'], coverage: '规则包规划中', example: '护肤品、彩妆、个护' },
  { code: 'FOOD_CONTACT', name: '食品接触材料', aliases: ['食品接触'], coverage: '规则包规划中', example: '餐具、水杯、厨房用品' },
  { code: 'TEXTILE', name: '纺织服装', aliases: ['纺织'], coverage: '规则包规划中', example: '服装、家纺、鞋帽' },
  { code: 'HOME', name: '家居用品', aliases: ['家居'], coverage: '规则包规划中', example: '收纳、厨具、装饰、小家电' },
  { code: 'MOTHER_BABY', name: '母婴用品', aliases: ['母婴'], coverage: '规则包规划中', example: '奶瓶、尿布、婴儿玩具、孕妇用品' },
  { code: 'PET', name: '宠物用品', aliases: ['宠物'], coverage: '规则包规划中', example: '宠物食品、玩具、牵引、清洁' },
  { code: 'SPORTS_OUTDOOR', name: '运动户外', aliases: ['运动户外'], coverage: '规则包规划中', example: '健身器材、露营、骑行、户外照明' },
  { code: 'AUTO_PARTS', name: '汽车配件', aliases: ['汽车配件'], coverage: '规则包规划中', example: '车载电子、内饰、维修工具' },
];

export const MARKETS = [
  { code: 'DE', name: '德国（DE）', language: 'de', coverage: '已覆盖' },
  { code: 'FR', name: '法国（FR）', language: 'fr', coverage: '已覆盖' },
  { code: 'IT', name: '意大利（IT）', language: 'it', coverage: '部分规则待核验' },
  { code: 'ES', name: '西班牙（ES）', language: 'es', coverage: '已覆盖' },
  { code: 'EU', name: '欧盟（EU）', language: 'en', coverage: '已覆盖' },
  { code: 'UK', name: '英国（UK）', language: 'en', coverage: '规则包规划中' },
  { code: 'US', name: '美国（US）', language: 'en', coverage: '规则包规划中' },
  { code: 'JP', name: '日本（JP）', language: 'ja', coverage: '规则包规划中' },
  { code: 'SEA', name: '东南亚（SEA）', language: 'en', coverage: '规则包规划中' },
  { code: 'ME', name: '中东（ME）', language: 'ar', coverage: '规则包规划中' },
  { code: 'AU', name: '澳大利亚（AU）', language: 'en', coverage: '规则包规划中' },
  { code: 'CA', name: '加拿大（CA）', language: 'en', coverage: '规则包规划中' },
  { code: 'KR', name: '韩国（KR）', language: 'ko', coverage: '规则包规划中' },
  { code: 'BR', name: '巴西（BR）', language: 'pt', coverage: '规则包规划中' },
  { code: 'IN', name: '印度（IN）', language: 'en', coverage: '规则包规划中' },
];

export const PLATFORMS = [
  { code: 'amazon', name: 'Amazon', coverage: '平台规则示例已覆盖' },
  { code: 'tiktok', name: 'TikTok Shop', coverage: '规则包规划中' },
  { code: 'temu', name: 'Temu', coverage: '规则包规划中' },
  { code: 'shopee', name: 'Shopee', coverage: '规则包规划中' },
  { code: 'aliexpress', name: '速卖通', coverage: '规则包规划中' },
  { code: 'independent', name: '独立站', coverage: '通用规则可用' },
];

export function coverageHint(category: string, market: string, platform: string) {
  const product = PRODUCT_TYPES.find((p) => p.code === category);
  const m = MARKETS.find((x) => x.code === market);
  const p = PLATFORMS.find((x) => x.code === platform);
  if (category === '3C_ACCESSORY' && ['DE', 'FR', 'IT', 'ES', 'EU'].includes(market)) {
    return `当前组合已覆盖：${product?.name} · ${m?.name} · ${p?.name}。`;
  }
  return `规则包提示：${product?.name || category} / ${m?.name || market} / ${p?.name || platform} 仍在扩展；AI 语义判断可对全类目/全市场提供辅助，结果需人工复核。`;
}