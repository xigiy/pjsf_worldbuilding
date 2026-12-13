/**
 * 导航与侧边栏数据（.vitepress/config.mts 与 scripts/build_public.py 共用）。
 *
 * - 每个分类下的条目顺序与 docs/索引.md 中该分类的顺序严格一致；
 * - text 为条目名（与词条一级标题一致），link 为站内绝对路径；
 * - 新增/改名/删除条目时，除 docs/索引.md、docs/关键词目录.md 外，也须同步本文件。
 */
export const topLinks = [
  { text: '首页', link: '/' },
  { text: '总索引', link: '/索引' },
  { text: '时间轴', link: '/时间轴' },
  { text: '关键词目录', link: '/关键词目录' }
]

export const groups = [
  {
    text: '世界观',
    items: [
      { text: 'starfield与虚空', link: '/世界观/starfield与虚空' },
      { text: '虚空原生物', link: '/世界观/虚空原生物' },
      { text: '意识到', link: '/世界观/意识到' },
      { text: '异识者', link: '/世界观/异识者' },
      { text: '虚空法则', link: '/世界观/虚空法则' },
      { text: '存续', link: '/世界观/存续' },
      { text: '星辉时间', link: '/世界观/星辉时间' },
      { text: '离散元素', link: '/世界观/离散元素' },
      { text: '超级大杂交', link: '/世界观/超级大杂交' },
      { text: '空间穿行', link: '/世界观/空间穿行' },
      { text: '签名机制', link: '/世界观/签名机制' },
      { text: '虚空物理细节', link: '/世界观/虚空物理细节' }
    ]
  },
  {
    text: '角色',
    items: [
      { text: '星溯', link: '/角色/星溯' },
      { text: '汐际', link: '/角色/汐际' },
      { text: '过清风', link: '/角色/过清风' }
    ]
  },
  {
    text: '地点',
    items: [
      { text: 'starfield城市集群', link: '/地点/starfield城市集群' },
      { text: '不夜城', link: '/地点/不夜城' },
      { text: '沧柯区', link: '/地点/沧柯区' },
      { text: '沧柯区三十三号学院', link: '/地点/沧柯区三十三号学院' },
      { text: '蓬山区', link: '/地点/蓬山区' },
      { text: '罗小黑战记副本', link: '/地点/罗小黑战记副本' },
      { text: '哪吒区', link: '/地点/哪吒区' },
      { text: '交通枢纽区', link: '/地点/交通枢纽区' },
      { text: '碎岛区', link: '/地点/碎岛区' },
      { text: 'limbowiki与phigros分城', link: '/地点/limbowiki与phigros分城' }
    ]
  },
  {
    text: '组织',
    items: [
      { text: 'starfield（维序组织）', link: '/组织/starfield' },
      { text: '星辉科技联合体（STA.tog）', link: '/组织/星辉科技联合体（STA.tog）' },
      { text: '原生物社会', link: '/组织/原生物社会' },
      { text: '辉原餐饮经营有限公司', link: '/组织/辉原餐饮经营有限公司' },
      {
        text: 'StarlifeDoctor（恒星医生医疗保障有限公司）',
        link: '/组织/StarlifeDoctor（恒星医生医疗保障有限公司）'
      }
    ]
  },
  {
    text: '事件',
    items: [
      { text: '主城建立', link: '/事件/主城建立' },
      { text: '罗小黑副本OOC事故', link: '/事件/罗小黑副本OOC事故' },
      { text: '组织成型', link: '/事件/组织成型' },
      { text: '登记系统故障', link: '/事件/登记系统故障' },
      { text: '不夜城落雪与分身开放', link: '/事件/不夜城落雪与分身开放' },
      { text: 'SCG高层罢免', link: '/事件/SCG高层罢免' }
    ]
  },
  {
    text: '特色设定',
    items: [
      { text: '显影科技', link: '/特色设定/显影科技' },
      { text: '远程供电技术', link: '/特色设定/远程供电技术' },
      { text: '分身科技', link: '/特色设定/分身科技' },
      { text: '认知滤网', link: '/特色设定/认知滤网' },
      { text: '兼容层', link: '/特色设定/兼容层' },
      { text: '星辉铁路网', link: '/特色设定/星辉铁路网' },
      { text: 'voidwaveOS', link: '/特色设定/voidwaveOS' },
      { text: 'Starfield的AI', link: '/特色设定/Starfield的AI' },
      { text: 'LMCARD', link: '/特色设定/LMCARD' },
      { text: '辉灵智能空间', link: '/特色设定/辉灵智能空间' }
    ]
  },
  {
    text: '风物特产',
    items: [
      { text: '星辉石系', link: '/风物特产/星辉石系' },
      { text: '核心晶材', link: '/风物特产/核心晶材' },
      { text: '风物特产材料', link: '/风物特产/风物特产材料' },
      { text: '市集摊位习俗', link: '/风物特产/市集摊位习俗' },
      { text: 'ST枪系', link: '/风物特产/ST枪系' }
    ]
  }
]
