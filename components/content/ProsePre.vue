<template>
    <div class="not-prose my-8 overflow-hidden rounded-xs border border-rule bg-paper-deep/60 dark:border-night-rule dark:bg-night-surface">
        <div class="flex items-center justify-between gap-4 border-b border-rule px-4 py-2 dark:border-night-rule">
            <span class="font-mono text-[11px] lowercase text-moss dark:text-night-moss">{{ language || 'code' }}</span>
            <button
                type="button"
                class="px-2 py-1 font-mono text-[11px] text-moss transition-colors hover:text-pine dark:text-night-moss dark:hover:text-mint"
                @click="copyCode"
            >
                {{ status === 'copied' ? 'Copied' : status === 'error' ? 'Try again' : 'Copy' }}
            </button>
            <span class="sr-only" aria-live="polite">
                {{ status === 'copied' ? 'Code copied' : status === 'error' ? 'Copy failed' : '' }}
            </span>
        </div>
        <pre :class="[$props.class, 'overflow-x-auto p-4 font-mono text-[13px] leading-6 text-ink dark:text-paper']"><slot /></pre>
    </div>
</template>

<script setup lang="ts">
const props = defineProps<{
    code?: string
    language?: string | null
    filename?: string | null
    highlights?: number[]
    meta?: string | null
    class?: string | null
}>()

const status = ref<'idle' | 'copied' | 'error'>('idle')
let resetTimer: ReturnType<typeof setTimeout> | undefined

const copyCode = async () => {
    if (!props.code) return
    try {
        await navigator.clipboard.writeText(props.code)
        status.value = 'copied'
    } catch {
        status.value = 'error'
    }
    if (resetTimer) clearTimeout(resetTimer)
    resetTimer = setTimeout(() => {
        status.value = 'idle'
    }, 2000)
}

onBeforeUnmount(() => {
    if (resetTimer) clearTimeout(resetTimer)
})
</script>
