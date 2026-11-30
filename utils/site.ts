export const siteUrl = 'https://denysmenfredy.github.io'
export const siteName = 'Denys Menfredy'
export const siteDescription = 'Denys Menfredy is a full-stack engineer building reliable AI systems, backend services, and modern web applications.'
export const authorName = 'Denys Menfredy'
export const authorJobTitle = 'Full-Stack AI Software Engineer'
export const authorLinks = [
    'https://github.com/DenysMenfredy',
    'https://linkedin.com/in/denysmenfredy',
]

export function absoluteUrl(path: string): string {
    return new URL(path, siteUrl).href
}

export function canonicalUrl(path: string): string {
    if (path === '/') return absoluteUrl('/')
    return absoluteUrl(`/${path.replace(/^\/+|\/+$/g, '')}/`)
}
