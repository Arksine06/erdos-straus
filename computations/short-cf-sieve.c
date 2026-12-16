/* Periodic masks on p = first + t * stride. Only the Python driver creates
   the congruence rules (period e, t0 mod e). This kernel computes the
   complement of their union. Unsigned 64-bit words, one bit per t. */
typedef unsigned long long U;
typedef unsigned int I;
#ifdef _WIN32
#define OUT __declspec(dllexport)
int DllMainCRTStartup(void *a, unsigned b, void *c) { return 1; }
#else
#define OUT
#endif
#define BLOCK 1024
typedef struct { I e, pos, count; U *bits; } Mask;
static inline I period_offset(U t, I e) { return t % e; }
OUT long long sieve(U length, I max_period, I n, const I *rules, U *out, U cap,
                     U *mem, U *scratch, Mask *m, I *order, I depth) {
    U idx = 0, total = 0;
    I k = 0;
    for (I e = 1; e <= max_period; e++) {
        m[e].e = e;
        m[e].bits = mem + idx;
        m[e].count = 0;
        m[e].pos = 0;
        idx += e;
    }
    for (I j = 0; j < n; ++j) {
        I e = rules[2*j], t = rules[2*j+1];
        U *b = m[e].bits;
        U v = 1ULL << (t&63);
        if (!(b[t>>6]&v)) { b[t>>6] |= v; m[e].count++; }
    }
    for (I e = 1; e <= max_period; ++e) {
        if (!m[e].count) continue;
        if (m[e].count == e) return 0;
        U *b = m[e].bits;
        /* Repeat the first e bits 64 times. */
        for (I i = e; i < 64*e; ++i)
            if ((b[(i-e)>>6] >> ((i-e)&63))&1) b[i>>6] |= 1ULL<<(i&63);
        I j = k++;
        while (j && m[order[j-1]].count * e < m[e].count * order[j-1]) {
            order[j] = order[j-1]; --j;
        }
        order[j] = e;
    }
    if (depth > k) depth = k;
    U words = (length+63)>>6;
    for (U start = 0; start < words; start += BLOCK) {
        I size = words-start<BLOCK ? (I)(words-start) : BLOCK;
        for (I j = 0; j < size; ++j) scratch[j] = 0;
        for (I h = 0; h < depth; ++h) {
            Mask *s = m + order[h];
            I from = s->pos, period = s->e;
            for (I j = 0; j < size;) {
                I len = (period-from < size-j ? period-from : size-j);
                U *ptr = s->bits + from;
                for (I i = 0; i < len; ++i) scratch[j+i] |= ptr[i];
                j += len;
                from = (from+len == period ? 0 : from+len);
            }
            s->pos = from;
        }
        for (I j = 0; j < size; ++j) {
            for (U live = ~scratch[j]; live; live &= live-1) {
                U t = ((start+j)<<6) + __builtin_ctzll(live);
                if (t >= length) continue;
                I h = depth;
                for (; h < k; ++h) {
                    Mask *s = m + order[h];
                    I u = period_offset(t, s->e);
                    if ((s->bits[u>>6] >> (u&63))&1) break;
                }
                if (h != k) continue;
                if (total >= cap) return -1;
                out[total++] = t;
            }
        }
    }
    return total;
}

/* For p = 1 (mod 8), (q/p) = (p/oddpart(q)). We know p mod q.
   This replay uses the Jacobi symbol instead of the original mod-4 shortcut. */
static int negative(I rem, I q) {
    while (!(q & 1)) q >>= 1;
    rem %= q;
    int sign = 1;
    while (rem) {
        while (!(rem & 1)) {
            rem >>= 1;
            if ((q & 7) == 3 || (q & 7) == 5) sign = -sign;
        }
        if ((rem & 3) == 3 && (q & 3) == 3) sign = -sign;
        I next = q % rem;
        q = rem;
        rem = next;
    }
    return q == 1 && sign == -1;
}

OUT void search(const U *p, I len, const I *qq, const U *inv, I n, I *answer) {
    for (I i=0; i<len; ++i) {
        U a=p[i];
        answer[i] = 0;
        for (I j=0; j<n; ++j) {
            I q = qq[j];
            if (q >= a) break;
            /* floor(2^64/q) underestimates the quotient by at most one. */
            U k = (U)(((__uint128_t) a * inv[j])>>64);
            U z = a - k*q;
            if (z>=q) z-=q;
            if (!z) continue;
            I r = q - (I) z;
            if ((q+1)%r) continue;
            if (negative((I)z, q)) {
                answer[i] = q;
                break;
            }
        }
    }
}
