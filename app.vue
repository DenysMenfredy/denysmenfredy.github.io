<template>
  <div>
    <NuxtLayout>
      <NuxtPage />
    </NuxtLayout>
  </div>
</template>

<script setup lang="ts">
import { authorJobTitle, authorLinks, authorName, canonicalUrl, siteDescription, siteName, siteUrl } from '~/utils/site'

const route = useRoute()

useHead({
  title: 'Denys Menfredy',
  titleTemplate: (title) => {
    if (!title || title === 'Denys Menfredy') return 'Denys Menfredy'
    return `${title} | Denys Menfredy`
  },
  meta: [
    { name: 'theme-color', content: '#FAFAF8', media: '(prefers-color-scheme: light)' },
    { name: 'theme-color', content: '#0D1110', media: '(prefers-color-scheme: dark)' }
  ],
  link: [
    { rel: 'canonical', href: () => canonicalUrl(route.path) },
    { rel: 'icon', type: 'image/x-icon', href: '/favicon.ico' }
  ],
  script: [{
    type: 'application/ld+json',
    innerHTML: JSON.stringify({
      '@context': 'https://schema.org',
      '@graph': [
        {
          '@type': 'WebSite',
          '@id': `${siteUrl}/#website`,
          name: siteName,
          url: siteUrl,
          description: siteDescription,
          inLanguage: 'en',
          author: { '@id': `${siteUrl}/#person` }
        },
        {
          '@type': 'Person',
          '@id': `${siteUrl}/#person`,
          name: authorName,
          jobTitle: authorJobTitle,
          url: canonicalUrl('/about'),
          sameAs: authorLinks
        }
      ]
    })
  }]
})

useSeoMeta({
  description: siteDescription,
  ogTitle: 'Denys Menfredy',
  ogDescription: 'Full-stack engineer building reliable AI systems, backend services, and modern web applications.',
  ogType: 'website',
  ogSiteName: 'Denys Menfredy',
  ogUrl: () => canonicalUrl(route.path),
  twitterCard: 'summary'
})
</script>
