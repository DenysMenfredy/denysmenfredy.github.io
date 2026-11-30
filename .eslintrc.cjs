module.exports = {
  root: true,
  extends: ['@nuxt/eslint-config'],
  ignorePatterns: ['.nuxt', '.output', 'dist', 'node_modules', '.data'],
  rules: {
    'vue/html-indent': 'off',
    'vue/max-attributes-per-line': 'off',
    'vue/singleline-html-element-content-newline': 'off',
    'vue/html-self-closing': 'off',
  },
}
