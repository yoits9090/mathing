#include <array>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>

using namespace std;

static const array<string, 6> H = {"ace", "adf", "bdf", "bdc", "afe", "bce"};
static const array<array<int, 5>, 3> PROFILES = {{{0, 1, 2, 4, 5},  // abcef, short d
                                                 {0, 1, 2, 3, 5},  // abcdf, short e
                                                 {0, 1, 2, 3, 4}}}; // abcde, short f

struct Witness {
    int period = 0;
    int start = 0;
    string factor;
    array<int, 3> parikh{};
};

static bool same_parikh(const string& x, const string& y) {
    array<int, 3> a{}, b{};
    for (char c : x) ++a[c - '0'];
    for (char c : y) ++b[c - '0'];
    return a == b;
}

static bool find_witness(const string& w, Witness& out) {
    array<array<int, 3>, 82> pref{};
    for (size_t i = 0; i < w.size(); ++i) {
        pref[i + 1] = pref[i];
        ++pref[i + 1][w[i] - '0'];
    }
    const int max_period = min(100, static_cast<int>(w.size()) / 2);
    for (int p = 2; p <= max_period; ++p) {
        for (int i = 0; i + 2 * p <= static_cast<int>(w.size()); ++i) {
            array<int, 3> left{}, right{};
            bool equal = true;
            for (int c = 0; c < 3; ++c) {
                left[c] = pref[i + p][c] - pref[i][c];
                right[c] = pref[i + 2 * p][c] - pref[i + p][c];
                if (left[c] != right[c]) equal = false;
            }
            if (equal) {
                out.period = p;
                out.start = i;
                out.factor = w.substr(i, 2 * p);
                out.parikh = left;
                return true;
            }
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
    if (source != "acebdfafeadfbdcbceacebceafe") return 2;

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
        const int x = source[i] - 'a', y = source[i + 1] - 'a';
        adjacent[x][y] = adjacent[y][x] = true;
    }

    ofstream large_witnesses("h6_exact5_lab49_h6_3_large_witnesses.tsv");
    large_witnesses << "long_profile\tshort_position\tg_a\tg_b\tg_c\tg_d\tg_e\tg_f\tperiod\tstart0\tfactor\tcount0\tcount1\tcount2\n";
    ofstream residuals("h6_exact5_lab49_h6_3_residuals.tsv");
    residuals << "long_profile\tshort_position\tg_a\tg_b\tg_c\tg_d\tg_e\tg_f\n";

    uint64_t total_maps = 0, local_period3_maps = 0;
    uint64_t scanned_after_local = 0, prefix_period2_to5_maps = 0;
    uint64_t prefix_period6_to100_maps = 0, residual_maps = 0;
    array<uint64_t, 101> witness_periods{};

    for (const auto& longs : PROFILES) {
        int short_position = -1;
        for (int x = 0; x < 6; ++x) {
            bool is_long = false;
            for (int y : longs) if (x == y) is_long = true;
            if (!is_long) {
                if (short_position != -1) return 3;
                short_position = x;
            }
        }
        if (short_position < 0) return 4;

        uint64_t profile_total = 0, profile_local3 = 0, profile_scanned = 0;
        uint64_t profile_short = 0, profile_large = 0, profile_residual = 0;
        array<string, 6> g;

        for (int i0 = 0; i0 < 27; ++i0) {
            for (int i1 = 0; i1 < 27; ++i1) {
                for (int i2 = 0; i2 < 27; ++i2) {
                    for (int i3 = 0; i3 < 27; ++i3) {
                        for (int i4 = 0; i4 < 27; ++i4) {
                            const array<int, 5> codes = {i0, i1, i2, i3, i4};
                            for (int j = 0; j < 5; ++j) g[longs[j]] = long_domain[codes[j]];

                            bool has_period3 = false;
                            for (int u = 0; u < 5; ++u)
                                for (int v = u + 1; v < 5; ++v)
                                    if (adjacent[longs[u]][longs[v]] &&
                                        same_parikh(g[longs[u]], g[longs[v]]))
                                        has_period3 = true;

                            if (has_period3) {
                                total_maps += 12;
                                profile_total += 12;
                                local_period3_maps += 12;
                                profile_local3 += 12;
                                continue;
                            }

                            for (int short_code = 0; short_code < 12; ++short_code) {
                                g[short_position] = short_domain[short_code];
                                ++total_maps;
                                ++profile_total;
                                ++scanned_after_local;
                                ++profile_scanned;

                                string mapped;
                                mapped.reserve(81);
                                for (char c : source) mapped += g[c - 'a'];
                                Witness w;
                                if (find_witness(mapped, w)) {
                                    ++witness_periods[w.period];
                                    if (w.period <= 5) {
                                        ++prefix_period2_to5_maps;
                                        ++profile_short;
                                    } else {
                                        ++prefix_period6_to100_maps;
                                        ++profile_large;
                                        for (int x : longs) large_witnesses << char('a' + x);
                                        large_witnesses << '\t' << char('a' + short_position) << '\t';
                                        for (int x = 0; x < 6; ++x) large_witnesses << g[x] << '\t';
                                        large_witnesses << w.period << '\t' << w.start << '\t' << w.factor << '\t'
                                                        << w.parikh[0] << '\t' << w.parikh[1] << '\t'
                                                        << w.parikh[2] << '\n';
                                    }
                                } else {
                                    ++residual_maps;
                                    ++profile_residual;
                                    for (int x : longs) residuals << char('a' + x);
                                    residuals << '\t' << char('a' + short_position) << '\t';
                                    for (int x = 0; x < 6; ++x) residuals << g[x] << '\t';
                                    residuals << '\n';
                                }
                            }
                        }
                    }
                }
            }
        }

        cout << "profile=";
        for (int x : longs) cout << char('a' + x);
        cout << " short=" << char('a' + short_position)
             << " total=" << profile_total << " local_K3=" << profile_local3
             << " scanned=" << profile_scanned << " prefix_K2_to5=" << profile_short
             << " prefix_K6_to100=" << profile_large << " residual=" << profile_residual << '\n';
    }

    cout << "source prefix h6^3(a): " << source << " (length " << source.size() << ")\n";
    cout << "maps=" << total_maps << " local_K3=" << local_period3_maps
         << " scanned_after_local=" << scanned_after_local
         << " prefix_K2_to5=" << prefix_period2_to5_maps
         << " prefix_K6_to100=" << prefix_period6_to100_maps
         << " residual=" << residual_maps << '\n';
    cout << "first-witness period histogram:";
    for (int p = 2; p <= 100; ++p)
        if (witness_periods[p]) cout << ' ' << p << ':' << witness_periods[p];
    cout << '\n';

    return total_maps == 516560652 &&
                   local_period3_maps == 346752684 &&
                   scanned_after_local == 169807968 &&
                   prefix_period2_to5_maps == 169807164 &&
                   prefix_period6_to100_maps == 804 &&
                   residual_maps == 0 &&
                   witness_periods[2] == 169701876 &&
                   witness_periods[3] == 99882 &&
                   witness_periods[4] == 4650 &&
                   witness_periods[5] == 756 &&
                   witness_periods[6] == 654 &&
                   witness_periods[7] == 150 &&
                   prefix_period2_to5_maps + prefix_period6_to100_maps + residual_maps ==
                       scanned_after_local
               ? 0
               : 1;
}
