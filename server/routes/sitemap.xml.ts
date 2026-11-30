import { queryCollection } from '#imports'
import { canonicalUrl } from '~/utils/site'

const staticPaths = [
    '/',
    '/blog/',
    '/experience/',
    '/about/',
    '/contact/',
]

export default defineEventHandler(async (event) => {
    const posts = await queryCollection(event, 'blog')
        .order('publishedAt', 'DESC')
        .all()

    const urls = [
        ...staticPaths.map(path => ({ loc: canonicalUrl(path), lastmod: undefined })),
        ...posts.map(post => ({
            loc: canonicalUrl(post.path),
            lastmod: new Date(post.updatedAt ?? post.publishedAt).toISOString().slice(0, 10),
        })),
    ]

    setHeader(event, 'content-type', 'application/xml; charset=utf-8')

    return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map(entry => `    <url>
        <loc>${entry.loc}</loc>${entry.lastmod ? `
        <lastmod>${entry.lastmod}</lastmod>` : ''}
    </url>`).join('\n')}
</urlset>
`
})
