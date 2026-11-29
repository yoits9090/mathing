#include <array>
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

    uint64_t tested = 0, rejected = 0;
    ofstream survivors("h6_nonuniform_one_len3_survivors.tsv");
    survivors << "long_letter\ta\tb\tc\td\te\tf\n";
    for (int long_letter = 0; long_letter < 6; ++long_letter) {
        for (int long_image = 0; long_image < 27; ++long_image) {
            for (uint32_t short_code = 0; short_code < 248832u; ++short_code) { // 12^5
                uint32_t n = short_code;
                array<string, 6> g;
                for (int x = 0; x < 6; ++x) {
                    if (x == long_letter) g[x] = long_domain[long_image];
                    else {
                        g[x] = short_domain[n % 12];
                        n /= 12;
                    }
                }
                ++tested;
                string out;
                out.reserve(81);
                for (char x : source) out += g[x - 'a'];
                if (has_short_abelian_square(out)) {
                    ++rejected;
                    continue;
                }
                survivors << long_letter;
                for (const string& image : g) survivors << '\t' << image;
                survivors << '\n';
            }
        }
    }
    cout << "direct source prefix: h6^3(a), length " << source.size() << "\n";
    cout << "exactly one image has length 3; the other five have length 1 or 2\n";
    cout << "morphisms checked: " << tested << " = 6*27*12^5\n";
    cout << "with explicit K=2..5 square in the mapped prefix: " << rejected << "\n";
    cout << "locally safe mappings: " << tested - rejected << "\n";
    return 0;
}
