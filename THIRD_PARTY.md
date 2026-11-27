# Ownership and third-party software

The [MIT license](LICENSE) covers Matteo Meciani’s own contributions to this repository to the extent he holds rights in them. Dependencies, third-party icons and browser-rendered system glyphs remain subject to their respective terms. The original launcher credits Matteo Meciani and describes the demos as fully AI-generated.

| Direct dependency | Use | Upstream license |
| --- | --- | --- |
| React and React DOM | Interface and rendering | [MIT](https://github.com/facebook/react/blob/main/LICENSE) |
| Recharts | Variational inference plots | [MIT](https://github.com/recharts/recharts/blob/main/LICENSE) |
| Lucide React | Variational inference control icons | [ISC and MIT for Feather-derived portions](https://github.com/lucide-icons/lucide/blob/main/LICENSE) |
| Vite | Development server and build | [MIT and bundled component notices](https://github.com/vitejs/vite/blob/main/LICENSE) |
| Vite React plugin | JSX transform and development refresh | [MIT](https://github.com/vitejs/vite-plugin-react/blob/main/LICENSE) |
| Tailwind CSS | Utility classes | [MIT](https://github.com/tailwindlabs/tailwindcss/blob/main/LICENSE) |
| PostCSS | CSS transformation | [MIT](https://github.com/postcss/postcss/blob/main/LICENSE) |
| Autoprefixer | CSS vendor prefixes | [MIT](https://github.com/postcss/autoprefixer/blob/main/LICENSE) |
| Playwright for Python | Optional browser verification | [Apache-2.0](https://github.com/microsoft/playwright-python/blob/main/LICENSE) |

All identified direct dependency projects publish licenses. All 216 dependency entries in the npm lockfile declare a license. Installations carry the upstream package notices. The source-only release excludes installed libraries and compiled bundles. Screenshots include Lucide control icons, whose notice follows below.

The original project tree at `1d44bd6` had no root license, report, course scaffold or separately attributed code repository. This edition adds the owner's requested license. The algorithm references are background reading. [References](README.md#references)

<details>
<summary>Lucide and Feather license notices</summary>

```text
ISC License

Copyright (c) for portions of Lucide are held by Cole Bemis 2013-2023 as part of Feather (MIT). All other copyright (c) for Lucide are held by Lucide Contributors 2025.

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

---

The MIT License (MIT) (for portions derived from Feather)

Copyright (c) 2013-2023 Cole Bemis

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</details>
