// @ts-check

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'CarLog',
  tagline: 'Приложение для учёта расходов на автомобиль',
  url: 'https://matthew2583.github.io',
  baseUrl: '/CarLog-OCA/',
  organizationName: 'matthew2583',
  projectName: 'CarLog-OCA',
  trailingSlash: false,
  onBrokenLinks: 'throw',

  i18n: {
    defaultLocale: 'ru',
    locales: ['ru'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          routeBasePath: '/',
          sidebarPath: './sidebars.js',
        },
        blog: false,
      },
    ],
  ],

  themeConfig: {
    navbar: {
      title: 'CarLog',
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'docsSidebar',
          position: 'left',
          label: 'Документация',
        },
        {
          href: 'https://github.com/matthew2583/CarLog-OCA',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      copyright: 'CarLog-OCA — документация собрана на Docusaurus',
    },
  },
};

module.exports = config;
