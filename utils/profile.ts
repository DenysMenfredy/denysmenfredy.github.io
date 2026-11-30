export interface ProfileRole {
    title: string
    period: string
    description?: string
}

export interface ProfileCompany {
    name: string
    context?: string
    roles: ProfileRole[]
}

export const skills = [
    { area: 'Languages', items: 'Python, TypeScript, JavaScript, SQL' },
    { area: 'Frontend', items: 'React, Next.js, Vue; API integration and application architecture' },
    { area: 'Backend', items: 'FastAPI, Flask, Node.js; REST APIs, validation, authentication, and authorization' },
    { area: 'Data and cloud', items: 'PostgreSQL, AWS; data modeling and cloud deployment' },
    { area: 'Applied AI', items: 'LLM integration, RAG, embeddings, vector search, LangChain, LangGraph, and agentic workflows' },
    { area: 'Engineering practice', items: 'System design, testing, CI/CD, observability, code review, mentoring, specifications, and architecture decision records' },
    { area: 'AI-assisted development', items: 'Claude Code and Codex; implementation guided by requirements, acceptance criteria, and human review' },
]

export const career: ProfileCompany[] = [
    {
        name: 'Abstra',
        context: 'Consulting engagement, Bayer Partner Experience',
        roles: [
            { title: 'AI Software Engineer at Bayer', period: 'Mar 2026 – Jun 2026', description: 'Consultant in Bayer’s Partner Experience division.' },
        ],
    },
    {
        name: 'Globo',
        context: 'Full-time',
        roles: [
            { title: 'Software Engineer', period: 'May 2023 – Mar 2026', description: 'Worked on production software, including an on-demand camera streaming platform. Mentored junior engineers and interns, reviewed code, and helped lead technical deliveries.' },
            { title: 'Junior Software Engineer', period: 'Mar 2023 – May 2023' },
        ],
    },
    {
        name: 'Meta Informática Brasil',
        context: 'Full-time',
        roles: [
            { title: 'Junior Software Engineer', period: 'Sep 2022 – Mar 2023' },
        ],
    },
    {
        name: 'Mezzomo Contabilidade',
        roles: [
            { title: 'Data Scientist Intern', period: 'Jun 2021 – Jan 2022' },
        ],
    },
    {
        name: 'Universidade Federal do Pará',
        roles: [
            { title: 'AI Research Student, part-time', period: 'Aug 2019 – Jul 2021' },
        ],
    },
]
