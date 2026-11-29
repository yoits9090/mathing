#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>

using namespace std;

static const array<string, 6> H = {"ace", "adf", "bdf", "bdc", "afe", "bce"};

static bool same_parikh(const string& x, const string& y) {
    array<int, 3> a{}, b{};
    for (char c : x) ++a[c - '0'];
    for (char c : y) ++b[c - '0'];
    return a == b;
}

static bool has_square_2_to_5(const string& w) {
    array<array<int, 3>, 82> pref{};
    for (size_t i = 0; i < w.size(); ++i) {
        pref[i + 1] = pref[i];
        ++pref[i + 1][w[i] - '0'];
    }
    for (int p = 2; p <= 5; ++p) {
        for (int i = 0; i + 2 * p <= static_cast<int>(w.size()); ++i) {
            bool equal = true;
            for (int c = 0; c < 3; ++c) {
                if (pref[i + p][c] - pref[i][c] !=
                    pref[i + 2 * p][c] - pref[i + p][c]) {
                    equal = false;
                    break;
                }
            }
            if (equal) return true;
        }
    }
    return false;
}

int main() {
    string source = "a";
    for (int n = 0; n < 3; ++n) {
        string next;
        next.reserve(source.size() * 3);
        for (char c : source) next += H[c - 'a'];
        source.swap(next);
    }

    array<string, 12> short_domain;
    int short_count = 0;
    for (char x = '0'; x <= '2'; ++x) short_domain[short_count++] = string(1, x);
    for (char x = '0'; x <= '2'; ++x)
        for (char y = '0'; y <= '2'; ++y)
            short_domain[short_count++] = string{x, y};

    array<string, 27> long_domain;
    for (int value = 0; value < 27; ++value)
        long_domain[value] = string{char('0' + value / 9),
                                    char('0' + (value / 3) % 3),
                                    char('0' + value % 3)};

    array<array<bool, 6>, 6> adjacent{};
    for (size_t i = 0; i + 1 < source.size(); ++i) {
        int x = source[i] - 'a', y = source[i + 1] - 'a';
        adjacent[x][y] = adjacent[y][x] = true;
    }

    ofstream survivors("h6_exact3_no_a_h6_3_survivors.tsv");
    survivors << "long_1\tlong_2\tlong_3\ta\tb\tc\td\te\tf\n";

    uint64_t total_maps = 0;
    uint64_t local_period3_maps = 0;
    uint64_t scanned_after_local = 0;
    uint64_t prefix_period2_to5_maps = 0;
    uint64_t residual_maps = 0;

    for (int l1 = 1; l1 < 6; ++l1) {
        for (int l2 = l1 + 1; l2 < 6; ++l2) {
            for (int l3 = l2 + 1; l3 < 6; ++l3) {
                const array<int, 3> longs = {l1, l2, l3};
                uint64_t profile_total = 0;
                uint64_t profile_local = 0;
                uint64_t profile_scanned = 0;
                uint64_t profile_short = 0;
                uint64_t profile_residual = 0;

                for (int i1 = 0; i1 < 27; ++i1) {
                    for (int i2 = 0; i2 < 27; ++i2) {
                        for (int i3 = 0; i3 < 27; ++i3) {
                            const array<int, 3> codes = {i1, i2, i3};
                            array<string, 6> g;
                            for (int k = 0; k < 3; ++k) g[longs[k]] = long_domain[codes[k]];

                            bool has_local_period3 = false;
                            for (int u = 0; u < 3; ++u)
                                for (int v = u + 1; v < 3; ++v)
                                    if (adjacent[longs[u]][longs[v]] &&
                                        same_parikh(g[longs[u]], g[longs[v]]))
                                        has_local_period3 = true;

                            if (has_local_period3) {
                                total_maps += 1728;
                                profile_total += 1728;
                                local_period3_maps += 1728;
                                profile_local += 1728;
                                continue;
                            }

                            for (uint32_t short_code = 0; short_code < 1728; ++short_code) {
                                uint32_t n = short_code;
                                for (int x = 0; x < 6; ++x) {
                                    if (x != l1 && x != l2 && x != l3) {
                                        g[x] = short_domain[n % 12];
                                        n /= 12;
                                    }
                                }
                                ++total_maps;
                                ++profile_total;
                                ++scanned_after_local;
                                ++profile_scanned;
                                string mapped;
                                mapped.reserve(81);
                                for (char c : source) mapped += g[c - 'a'];
                                if (has_square_2_to_5(mapped)) {
                                    ++prefix_period2_to5_maps;
                                    ++profile_short;
                                } else {
                                    ++residual_maps;
                                    ++profile_residual;
                                    survivors << l1 << '\t' << l2 << '\t' << l3;
                                    for (const string& image : g) survivors << '\t' << image;
                                    survivors << '\n';
                                }
                            }
                        }
                    }
                }
                cout << "long positions " << l1 << ',' << l2 << ',' << l3
                     << ": total=" << profile_total
                     << " local_period3=" << profile_local
                     << " scanned=" << profile_scanned
                     << " prefix_period2_to5=" << profile_short
                     << " residual=" << profile_residual << '\n';
            }
        }
    }

    cout << "source prefix h6^3(a): " << source << " (length " << source.size() << ")\n";
    cout << "scope: exactly three length-3 images, at positions not containing a; other images have length 1 or 2\n";
    cout << "maps=" << total_maps << " local_period3=" << local_period3_maps
         << " scanned_after_local=" << scanned_after_local
         << " prefix_period2_to5=" << prefix_period2_to5_maps
         << " residual=" << residual_maps << '\n';
    return total_maps == 340122240 &&
                   local_period3_maps + prefix_period2_to5_maps + residual_maps == total_maps
               ? 0
               : 1;
}
