import { defineConfig } from 'vitepress'

/**
 * 公开版（scripts/build_public.py）通过环境变量切换：
 * - PUBLIC_BUILD=1 → 读取脚本生成的过滤版导航数据 .build/nav-public.mjs
 * - VP_SRC         → 内容根（默认 docs，公开版为 .build/docs）
 * - VP_OUT         → 输出目录（默认 .vitepress/dist，公开版为 .build/dist）
 */
const publicBuild = process.env.PUBLIC_BUILD === '1'
const navSource = publicBuild ? '../.build/nav-public.mjs' : './nav-data.mjs'
const { topLinks, groups } = await import(navSource)

// 中文分词：中文按单字 + 相邻二字切分，保证本地搜索能命中中文正文
const CJK_CHAR = /[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]/
const CJK_RUN =
  /[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+|[^\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+/g

function tokenize(text: string): string[] {
  if (!text) return []
  const tokens: string[] = []
  for (const word of String(text).toLowerCase().split(/[\s\p{P}\p{Z}]+/u)) {
    if (!word) continue
    for (const run of word.match(CJK_RUN) ?? []) {
      if (!CJK_CHAR.test(run)) {
        tokens.push(run)
        continue
      }
      const chars = Array.from(run)
      for (let i = 0; i < chars.length; i++) {
        tokens.push(chars[i])
        if (i + 1 < chars.length) tokens.push(chars[i] + chars[i + 1])
      }
    }
  }
  return tokens
}

export default defineConfig({
  lang: 'zh-CN',
  title: '星之辉域设定集',
  description: 'starfield（星之辉域）世界观百科：虚空、原生物、星辉铁路与六大分类词条',
  base: '/pjsf_worldbuilding/',
  srcDir: process.env.VP_SRC || 'docs',
  srcExclude: ['**/_规则.md'],
  outDir: process.env.VP_OUT || undefined,
  cleanUrls: true,
  lastUpdated: true,

  // 本地搜索索引（含全站正文）本身就有数百 KB，放宽默认的 500 KB 分块告警
  vite: {
    build: {
      chunkSizeWarningLimit: 1024
    }
  },

  themeConfig: {
    outline: { level: [2, 3], label: '本页目录' },

    nav: [...topLinks, ...groups.map((group) => ({ text: group.text, items: group.items }))],

    sidebar: groups.map((group) => ({ text: group.text, items: group.items })),

    search: {
      provider: 'local',
      options: {
        detailedView: true,
        translations: {
          button: { buttonText: '搜索文档', buttonAriaLabel: '搜索文档' },
          modal: {
            displayDetails: '展开详情',
            resetButtonTitle: '清除查询条件',
            backButtonTitle: '关闭搜索',
            noResultsText: '没有找到相关结果',
            footer: {
              selectText: '选择',
              navigateText: '切换',
              closeText: '关闭'
            }
          }
        },
        miniSearch: {
          options: { tokenize }
        }
      }
    },

    docFooter: { prev: '上一页', next: '下一页' },
    lastUpdated: {
      text: '最后更新',
      formatOptions: { dateStyle: 'medium', timeStyle: 'short', forceLocale: true }
    },
    returnToTopLabel: '返回顶部',
    sidebarMenuLabel: '目录',
    darkModeSwitchLabel: '主题',
    lightModeSwitchTitle: '切换到浅色模式',
    darkModeSwitchTitle: '切换到深色模式',
    skipToContentLabel: '跳到正文',

    notFound: {
      title: '页面不存在',
      quote: '这一页大概掉进虚空里了。',
      linkLabel: '回到首页',
      linkText: '返回首页'
    },

    footer: {
      message: '设定内容持续整理中',
      copyright: 'starfield 设定库'
    }
  }
})
