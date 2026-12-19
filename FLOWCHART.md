# scope-hunter Flowchart

```mermaid
flowchart TD
    A[Mulai: target dari Abi] --> B[1. scope-check<br/>baca program, scope, reward, KYC, umur, payout]
    B --> C{In scope dan<br/>payout aman?}
    C -- Tidak --> X[Stop, cari target lain]
    C -- Ya --> D[2. recon<br/>route, subdomain in-scope, JS bundle, API map]
    D --> E[3. js-analysis<br/>endpoint, sink, postMessage, secret, parameter]
    E --> F{Pilih jalur serangan}
    F --> G[4. web-vuln<br/>XSS, injection, redirect, cache]
    F --> H[5. api-audit<br/>IDOR, authz, rate limit, data leak]
    F --> I[6. auth-session<br/>login, signature, replay, fixation]
    F --> J[7. wallet-web3<br/>parameter transaksi, contract substitution]
    F --> K[8. smart-contract<br/>audit kode, fork lokal, PoC]
    G --> L{Ada temuan?}
    H --> L
    I --> L
    J --> L
    K --> L
    L -- Tidak --> M[Rotasi bug class / target<br/>catat dead end]
    M --> F
    L -- Ya --> N[9. chaining<br/>gabung A ke B ke C naikkan impact]
    N --> O[10. validation<br/>7-question gate, known issue, duplicate]
    O --> P{Lolos gate?}
    P -- Tidak --> M
    P -- Ya --> Q[11. report-writing<br/>PoC, impact, langkah reproduksi, fix]
    Q --> R[12. payout-check<br/>wallet, KYC, umur, metode bayar]
    R --> S[Submit oleh Abi<br/>pantau triage]
    S --> T{Selesai}
    T -- Ditolak --> M
    T -- Dibayar --> U[Catat hasil, update skill]
```

## Aturan alur
- scope-check selalu pertama, tidak ada testing sebelum scope jelas.
- Satu target satu sesi, satu bug class sekali jalan.
- validation gagal berarti balik hunt, bukan maksa report.
- payout-check sebelum submit, bukan sesudah menang.
- Submit akun Abi sendiri, Joko tidak login akun Abi.

## Prinsip general
Skill ini general untuk bug apa aja: web, API, auth, wallet, smart contract, platform apa aja (Immunefi, HackerOne, Bugcrowd, Intigriti, Cantina, program mandiri). DAWN cuma target pertama, bukan batas skill.
