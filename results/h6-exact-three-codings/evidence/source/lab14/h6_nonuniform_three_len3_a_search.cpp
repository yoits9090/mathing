#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>

using namespace std;

static const array<string, 6> H = {"ace", "adf", "bdf", "bdc", "afe", "bce"};

static bool has_short_abelian_square(const string& w) {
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
        for (char x : source) next += H[x - 'a'];
        source.swap(next);
    }

    array<string, 12> short_domain;
    int d = 0;
    for (char x = '0'; x <= '2'; ++x) short_domain[d++] = string(1, x);
    for (char x = '0'; x <= '2'; ++x)
        for (char y = '0'; y <= '2'; ++y)
            short_domain[d++] = string(1, x) + y;
    array<string, 27> long_domain;
    for (int value = 0; value < 27; ++value)
        long_domain[value] = string{char('0' + value / 9),
                                    char('0' + (value / 3) % 3),
                                    char('0' + value % 3)};

    constexpr uint64_t PER_TRIPLE = 27ull * 27ull * 27ull * 1728ull;
    constexpr uint64_t TOTAL = 10ull * PER_TRIPLE;
    uint64_t tested = 0, rejected = 0;
    ofstream out_file("h6_nonuniform_three_len3_a_survivors.tsv");
    out_file << "long_letter_1\tlong_letter_2\tlong_letter_3\ta\tb\tc\td\te\tf\n";

    for (int first = 0; first < 1; ++first) {
        for (int second = 1; second < 6; ++second) {
            for (int third = second + 1; third < 6; ++third) {
                for (int first_image = 0; first_image < 27; ++first_image) {
                    for (int second_image = 0; second_image < 27; ++second_image) {
                        for (int third_image = 0; third_image < 27; ++third_image) {
                            for (uint32_t short_code = 0; short_code < 1728u; ++short_code) { // 12^3
                                uint32_t n = short_code;
                                array<string, 6> g;
                                for (int x = 0; x < 6; ++x) {
                                    if (x == first) g[x] = long_domain[first_image];
                                    else if (x == second) g[x] = long_domain[second_image];
                                    else if (x == third) g[x] = long_domain[third_image];
                                    else { g[x] = short_domain[n % 12]; n /= 12; }
                                }
                                ++tested;
                                string mapped;
                                mapped.reserve(81);
                                for (char x : source) mapped += g[x - 'a'];
                                if (has_short_abelian_square(mapped)) {
                                    ++rejected;
                                } else {
                                    out_file << first << '\t' << second << '\t' << third;
                                    for (const string& image : g) out_file << '\t' << image;
                                    out_file << '\n';
                                }
                                if (tested % 10000000ull == 0) {
                                    cerr << "tested=" << tested << "/" << TOTAL
                                         << " prefix_survivors=" << tested - rejected << "\n";
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    cout << "direct source prefix: h6^3(a), length " << source.size() << "\n";
    cout << "exactly three images have length 3, and their positions include a\n";
    cout << "morphisms checked: " << tested << " = 10*27^3*12^3\n";
    cout << "with explicit K=2..5 square in the mapped prefix: " << rejected << "\n";
    cout << "prefix survivors: " << tested - rejected << "\n";
    return tested == TOTAL ? 0 : 1;
}
