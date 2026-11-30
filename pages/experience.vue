<template>
    <div class="mx-auto max-w-6xl px-5 pb-20 pt-14 sm:px-8 sm:pt-20 lg:pt-24">
        <header class="grid gap-12 lg:grid-cols-[1.1fr_0.9fr] lg:items-end">
            <div>
                <h1 class="max-w-3xl text-balance font-display text-[clamp(3rem,6vw,5rem)] leading-[0.94] tracking-[-0.045em] text-ink dark:text-paper">Experience.</h1>
                <p class="mt-6 max-w-2xl text-lg leading-8 text-moss dark:text-night-moss">
                    Full-Stack AI Software Engineer with around five years of experience building web applications, backend services, and AI-powered products.
                </p>
                <p class="mt-4 max-w-2xl text-base leading-7 text-moss dark:text-night-moss">
                    I work primarily with Python and TypeScript, taking features from requirements and architecture through implementation, deployment, and iteration.
                </p>
                <div class="mt-8 flex flex-wrap items-center gap-x-6 gap-y-3 text-sm font-medium">
                    <NuxtLink to="/contact" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">Contact</NuxtLink>
                    <NuxtLink to="/about" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">About</NuxtLink>
                    <NuxtLink to="/blog" class="text-ink underline decoration-rule decoration-1 underline-offset-4 transition-colors hover:text-pine hover:decoration-pine dark:text-paper dark:decoration-night-rule dark:hover:text-mint dark:hover:decoration-mint">Blog</NuxtLink>
                </div>
            </div>

            <dl class="grid grid-cols-2 gap-x-6 gap-y-5 border-t border-rule pt-6 text-sm dark:border-night-rule lg:border-t-0 lg:pt-0">
                <div>
                    <dt class="text-moss dark:text-night-moss">Focus</dt>
                    <dd class="mt-1 font-medium text-ink dark:text-paper">Applied AI and full-stack systems</dd>
                </div>
                <div>
                    <dt class="text-moss dark:text-night-moss">Status</dt>
                    <dd class="mt-1 font-medium text-ink dark:text-paper">Open to roles and consulting</dd>
                </div>
            </dl>
        </header>

        <section class="mt-16 border-t border-rule pt-10 dark:border-night-rule">
            <SectionHeading title="Roles and experience." description="A progression from early data and software roles into full-stack and applied AI engineering." />
            <div class="mt-10 border-t border-rule dark:border-night-rule">
                <article v-for="company in career" :key="company.name" class="grid gap-6 border-b border-rule py-8 last:border-b-0 dark:border-night-rule md:grid-cols-[14rem_minmax(0,1fr)] md:gap-12">
                    <div>
                        <h3 class="font-display text-2xl tracking-tight text-ink dark:text-paper">{{ company.name }}</h3>
                        <p v-if="company.context" class="mt-1 text-sm text-moss dark:text-night-moss">{{ company.context }}</p>
                    </div>
                    <ol class="space-y-6 border-l border-rule pl-5 dark:border-night-rule">
                        <li v-for="role in company.roles" :key="`${role.title}-${role.period}`" class="relative">
                            <span class="absolute -left-[1.65rem] top-2 h-2 w-2 bg-pine dark:bg-mint" aria-hidden="true"></span>
                            <div class="flex flex-col justify-between gap-1 sm:flex-row sm:items-baseline sm:gap-4">
                                <h4 class="font-medium text-ink dark:text-paper">{{ role.title }}</h4>
                                <span class="shrink-0 font-mono text-xs text-moss dark:text-night-moss">{{ role.period }}</span>
                            </div>
                            <p v-if="role.description" class="mt-2 max-w-2xl text-sm leading-6 text-moss dark:text-night-moss">{{ role.description }}</p>
                        </li>
                    </ol>
                </article>
            </div>
        </section>

        <section class="mt-16 border-t border-rule pt-10 dark:border-night-rule">
            <SectionHeading title="A practical, full-stack toolkit." />
            <div class="mt-8 border-y border-rule dark:border-night-rule">
                <dl class="divide-y divide-rule dark:divide-night-rule sm:hidden">
                    <div v-for="row in skills" :key="row.area" class="py-4">
                        <dt class="text-sm font-medium text-ink dark:text-paper">{{ row.area }}</dt>
                        <dd class="mt-1 text-sm leading-6 text-moss dark:text-night-moss">{{ row.items }}</dd>
                    </div>
                </dl>
                <table class="hidden w-full table-fixed border-collapse text-left sm:table">
                    <thead class="sr-only">
                        <tr><th scope="col">Area</th><th scope="col">Skills</th></tr>
                    </thead>
                    <tbody>
                        <tr v-for="row in skills" :key="row.area" class="border-b border-rule last:border-0 dark:border-night-rule">
                            <th scope="row" class="w-[27%] px-4 py-4 align-top text-sm font-medium text-ink dark:text-paper sm:px-6">{{ row.area }}</th>
                            <td class="break-words px-4 py-4 text-sm leading-6 text-moss dark:text-night-moss sm:px-6 sm:text-base">{{ row.items }}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </section>

        <section class="mt-16 border-t border-rule pt-10 dark:border-night-rule">
            <SectionHeading title="Selected work." description="A small public record of projects and the systems behind them." />
            <div class="mt-10 border-t border-rule dark:border-night-rule">
                <article class="grid gap-6 border-b border-rule py-8 dark:border-night-rule md:grid-cols-[14rem_minmax(0,1fr)] md:gap-12">
                    <div>
                        <h3 class="font-display text-2xl tracking-tight text-ink dark:text-paper">This site</h3>
                        <p class="mt-1 text-sm text-moss dark:text-night-moss">Personal engineering blog and portfolio</p>
                    </div>
                    <div>
                        <p class="max-w-2xl text-base leading-7 text-moss dark:text-night-moss">
                            A static, content-driven site for technical writing and professional background. The build keeps the reading experience fast while leaving the content easy to maintain.
                        </p>
                        <dl class="mt-5 grid gap-4 text-sm sm:grid-cols-3">
                            <div>
                                <dt class="font-mono text-xs text-moss dark:text-night-moss">Stack</dt>
                                <dd class="mt-1 text-ink dark:text-paper">Nuxt 3, Vue, Tailwind CSS, Nuxt Content</dd>
                            </div>
                            <div>
                                <dt class="font-mono text-xs text-moss dark:text-night-moss">Status</dt>
                                <dd class="mt-1 text-ink dark:text-paper">Live</dd>
                            </div>
                            <div>
                                <dt class="font-mono text-xs text-moss dark:text-night-moss">Source</dt>
                                <dd class="mt-1">
                                    <a href="https://github.com/DenysMenfredy/denysmenfredy.github.io" target="_blank" rel="noopener noreferrer" class="text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">GitHub</a>
                                </dd>
                            </div>
                        </dl>
                    </div>
                </article>
                <article class="grid gap-6 border-b border-rule py-8 dark:border-night-rule md:grid-cols-[14rem_minmax(0,1fr)] md:gap-12">
                    <div>
                        <h3 class="font-display text-2xl tracking-tight text-ink dark:text-paper">Vautrin OS</h3>
                        <p class="mt-1 text-sm text-moss dark:text-night-moss">Independent product</p>
                    </div>
                    <div>
                        <p class="max-w-2xl text-base leading-7 text-moss dark:text-night-moss">
                            Independent product work outside client engagements. Public details are not available yet.
                        </p>
                    </div>
                </article>
                <p class="mt-6 text-sm text-moss dark:text-night-moss">
                    Architecture notes and implementation write-ups live in the
                    <NuxtLink to="/blog" class="text-pine underline decoration-pine/30 underline-offset-4 transition-colors hover:decoration-pine dark:text-mint dark:decoration-mint/30 dark:hover:decoration-mint">blog</NuxtLink>.
                </p>
            </div>
        </section>

        <section class="mt-16 bg-pine-deep text-paper">
            <div class="mx-auto flex max-w-6xl flex-col gap-6 px-5 py-14 sm:px-8 sm:py-16 md:flex-row md:items-end md:justify-between">
                <div>
                    <h2 class="max-w-2xl font-display text-4xl tracking-tight sm:text-5xl">Let's build reliable products.</h2>
                    <p class="mt-3 max-w-xl text-base leading-7 text-paper/85">Open to full-time roles, consulting, and technical conversations.</p>
                </div>
                <div class="flex flex-wrap gap-3 text-sm font-medium">
                    <a href="mailto:denys.menfredy7@gmail.com" class="border border-paper/30 px-5 py-3 text-paper transition-colors hover:bg-paper hover:text-pine-deep">Email</a>
                    <NuxtLink to="/contact" class="border border-paper/30 px-5 py-3 text-paper transition-colors hover:bg-paper hover:text-pine-deep">Contact</NuxtLink>
                </div>
            </div>
        </section>
    </div>
</template>

<script setup lang="ts">
import { career, skills } from '~/utils/profile'

useSeoMeta({
    title: 'Experience',
    description: 'Professional experience, engineering skills, and selected work from Denys Menfredy, a full-stack AI software engineer.',
    ogTitle: 'Experience | Denys Menfredy',
    ogDescription: 'Professional experience, engineering skills, and selected work from Denys Menfredy, a full-stack AI software engineer.',
})
</script>
