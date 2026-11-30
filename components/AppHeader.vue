<template>
    <header class="sticky top-0 z-50 border-b border-rule/80 bg-paper/90 backdrop-blur dark:border-night-rule dark:bg-night/90">
        <div class="mx-auto flex h-16 max-w-6xl items-center justify-between px-5 sm:px-8">
            <NuxtLink to="/#top" class="group flex items-center gap-2" @click="closeMenu">
                <span class="h-2 w-2 bg-pine dark:bg-mint" aria-hidden="true"></span>
                <span class="font-display text-lg font-semibold tracking-tight text-ink transition-colors group-hover:text-pine dark:text-paper dark:group-hover:text-mint sm:text-xl">Denys Menfredy</span>
            </NuxtLink>

            <div class="flex items-center gap-1 sm:gap-2">
                <nav class="hidden items-center gap-7 md:flex" aria-label="Primary">
                    <NuxtLink
                        v-for="item in menuItems"
                        :key="item.id"
                        :to="item.path"
                        :aria-current="isActive(item) ? 'page' : undefined"
                        :class="isActive(item)
                            ? 'text-pine after:scale-x-100 hover:text-pine dark:text-mint dark:hover:text-mint'
                            : 'text-moss after:scale-x-0 hover:text-ink dark:text-night-muted dark:hover:text-paper'"
                        class="relative py-2 text-sm font-medium transition-colors after:absolute after:-bottom-0.5 after:left-0 after:h-px after:w-full after:origin-left after:bg-pine after:transition-transform after:content-[''] motion-reduce:transition-none dark:after:bg-mint"
                    >
                        {{ item.title }}
                    </NuxtLink>
                </nav>

                <button
                    type="button"
                    class="inline-flex h-11 w-11 items-center justify-center text-moss transition-colors hover:text-pine focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-pine dark:text-night-muted dark:hover:text-mint dark:focus-visible:outline-mint"
                    :aria-label="isDark ? 'Switch to light mode' : 'Switch to dark mode'"
                    @click="toggleColorMode"
                >
                    <ColorScheme placeholder="·" tag="span" class="flex h-5 w-5 items-center justify-center text-lg leading-none">
                        <svg
                            v-if="colorMode.value === 'dark'"
                            aria-hidden="true"
                            focusable="false"
                            class="h-5 w-5"
                            viewBox="0 0 24 24"
                            fill="none"
                            stroke="currentColor"
                            stroke-width="1.6"
                            stroke-linecap="round"
                            stroke-linejoin="round"
                        >
                            <circle cx="12" cy="12" r="4" />
                            <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41" />
                        </svg>
                        <svg
                            v-else
                            aria-hidden="true"
                            focusable="false"
                            class="h-5 w-5"
                            viewBox="0 0 24 24"
                            fill="none"
                            stroke="currentColor"
                            stroke-width="1.6"
                            stroke-linecap="round"
                            stroke-linejoin="round"
                        >
                            <path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5a8.5 8.5 0 1 0 11 11Z" />
                        </svg>
                    </ColorScheme>
                </button>

                <button
                    type="button"
                    class="inline-flex h-11 w-11 items-center justify-center text-ink transition-colors hover:text-pine focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-pine dark:text-paper dark:hover:text-mint dark:focus-visible:outline-mint md:hidden"
                    :aria-expanded="showMenu"
                    aria-controls="mobile-navigation"
                    aria-label="Toggle menu"
                    @click="toggleMenu"
                >
                    <svg
                        v-if="!showMenu"
                        aria-hidden="true"
                        focusable="false"
                        class="h-5 w-5"
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        stroke-width="1.6"
                        stroke-linecap="round"
                    >
                        <path d="M4 7h16M4 12h16M4 17h16" />
                    </svg>
                    <svg
                        v-else
                        aria-hidden="true"
                        focusable="false"
                        class="h-5 w-5"
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        stroke-width="1.6"
                        stroke-linecap="round"
                    >
                        <path d="M6 6l12 12M18 6L6 18" />
                    </svg>
                </button>
            </div>
        </div>

        <Transition
            enter-active-class="transition-opacity duration-200 ease-out motion-reduce:transition-none"
            enter-from-class="opacity-0"
            enter-to-class="opacity-100"
            leave-active-class="transition-opacity duration-150 ease-in motion-reduce:transition-none"
            leave-from-class="opacity-100"
            leave-to-class="opacity-0"
        >
            <div
                v-if="showMenu"
                class="absolute inset-x-0 top-full h-[calc(100dvh-4rem)] bg-ink/20 md:hidden dark:bg-black/40"
                aria-hidden="true"
                @click="closeMenu"
            ></div>
        </Transition>

        <Transition
            enter-active-class="transition duration-200 ease-out motion-reduce:transition-none"
            enter-from-class="opacity-0 -translate-y-1"
            enter-to-class="opacity-100 translate-y-0"
            leave-active-class="transition duration-150 ease-in motion-reduce:transition-none"
            leave-from-class="opacity-100 translate-y-0"
            leave-to-class="opacity-0 -translate-y-1"
        >
            <nav
                v-show="showMenu"
                id="mobile-navigation"
                class="absolute inset-x-0 top-full max-h-[calc(100dvh-4rem)] overflow-y-auto border-t border-rule bg-paper shadow-lg md:hidden dark:border-night-rule dark:bg-night"
                aria-label="Mobile"
            >
                <div class="mx-auto flex max-w-6xl flex-col px-5 py-3 sm:px-8">
                    <NuxtLink
                        v-for="item in menuItems"
                        :key="item.id"
                        :to="item.path"
                        :aria-current="isActive(item) ? 'page' : undefined"
                        :class="isActive(item) ? 'text-pine dark:text-mint' : 'text-ink dark:text-paper'"
                        class="border-b border-rule py-3 text-base font-medium last:border-b-0 hover:text-pine dark:border-night-rule dark:hover:text-mint"
                        @click="closeMenu"
                    >
                        {{ item.title }}
                    </NuxtLink>
                </div>
            </nav>
        </Transition>
    </header>
</template>

<script setup lang="ts">
const showMenu = ref(false)
const isDark = ref(false)
// @ts-expect-error injected by @nuxtjs/color-mode
const colorMode = useColorMode()

const route = useRoute()

const menuItems = [
    { id: 'about', title: 'About', path: '/about' },
    { id: 'blog', title: 'Blog', path: '/blog' },
    { id: 'contact', title: 'Contact', path: '/contact' },
]

const isActive = (item: typeof menuItems[number]) => {
    if (item.id === 'blog') return route.path === '/blog' || route.path.startsWith('/blog/')
    return route.path === item.path
}

const toggleMenu = () => {
    showMenu.value = !showMenu.value
}

const closeMenu = () => {
    showMenu.value = false
}

const syncColorMode = () => {
    isDark.value = document.documentElement.classList.contains('dark')
}

const toggleColorMode = () => {
    colorMode.preference = isDark.value ? 'light' : 'dark'
    nextTick(syncColorMode)
}

watch(() => colorMode.value, syncColorMode)
watch(() => route.path, closeMenu)

const handleResize = () => {
    closeMenu()
}

const handleKeydown = (event: KeyboardEvent) => {
    if (event.key === 'Escape' && showMenu.value) {
        closeMenu()
    }
}

onMounted(() => {
    syncColorMode()
    document.addEventListener('keydown', handleKeydown)
    window.addEventListener('resize', handleResize)
})

onBeforeUnmount(() => {
    document.removeEventListener('keydown', handleKeydown)
    window.removeEventListener('resize', handleResize)
})
</script>
