#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>

using namespace std;

static const array<string, 6> H = {"ace", "adf", "bdf", "bdc", "afe", "bce"};

static bool first_short_abelian_square(const string& w, int& period,
                                      int& start, string& factor) {
    array<array<int, 3>, 487> pref{};
    for (size_t i = 0; i < w.size(); ++i) {
        pref[i + 1] = pref[i];
        ++pref[i + 1][w[i] - '0'];
    }
    for (int p = 2; p <= 5; ++p) {
        for (int i = 0; i + 2 * p <= static_cast<int>(w.size()); ++i) {
            bool equal = true;
            for (int c = 0; c < 3; ++c) {
                const int left = pref[i + p][c] - pref[i][c];
                const int right = pref[i + 2 * p][c] - pref[i + p][c];
                if (left != right) { equal = false; break; }
            }
            if (equal) {
                period = p;
                start = i;
                factor = w.substr(i, 2 * p);
                return true;
            }
        }
    }
    return false;
}

int main(int argc, char** argv) {
    const int iterations = argc > 1 ? stoi(argv[1]) : 3;
    string source2 = "a";
    for (int n = 0; n < 2; ++n) {
        string next;
        next.reserve(source2.size() * 3);
        for (char x : source2) next += H[x - 'a'];
        source2.swap(next);
    }
    string source = source2;
    for (int n = 2; n < iterations; ++n) {
        string next;
        next.reserve(source.size() * 3);
        for (char x : source) next += H[x - 'a'];
        source.swap(next);
    }
    array<string, 12> images;
    int d = 0;
    for (char x = '0'; x <= '2'; ++x) images[d++] = string(1, x);
    for (char x = '0'; x <= '2'; ++x)
        for (char y = '0'; y <= '2'; ++y)
            images[d++] = string(1, x) + y;

    uint64_t mappings_with_witness = 0;
    uint64_t h2_with_witness = 0;
    uint64_t h2_survivors = 0;
    uint64_t max_output = 0;
    ofstream cert("h6_nonuniform_len12_residuals.tsv");
    cert << "a\tb\tc\td\te\tf\tperiod\tstart\tfactor\n";
    for (uint32_t code = 0; code < 2985984u; ++code) {
        uint32_t n = code;
        array<const string*, 6> g{};
        for (int x = 0; x < 6; ++x) {
            g[x] = &images[n % 12];
            n /= 12;
        }
        string out;
        out.reserve(486);
        for (char x : source) out += *g[x - 'a'];
        if (out.size() > max_output) max_output = out.size();
        int p3 = 0, start3 = 0;
        string square3;
        if (first_short_abelian_square(out, p3, start3, square3)) {
            ++mappings_with_witness;
            string out2;
            out2.reserve(18);
            for (char x : source2) out2 += *g[x - 'a'];
            int p2 = 0, start2 = 0;
            string square2;
            const bool h2safe = !first_short_abelian_square(out2, p2, start2, square2);
            if (h2safe) {
                ++h2_survivors;
                cert << *g[0] << '\t' << *g[1] << '\t' << *g[2] << '\t'
                     << *g[3] << '\t' << *g[4] << '\t' << *g[5] << '\t'
                     << p3 << '\t' << start3 << '\t' << square3 << '\n';
            } else {
                ++h2_with_witness;
            }
        }
    }
    cout << "direct source prefix: h6^" << iterations << "(a), length " << source.size() << "\n";
    cout << "mapped output maximum length: " << max_output << "\n";
    cout << "distinct length-1-or-2 morphisms checked: 2985984\n";
    cout << "with explicit K=2..5 square in mapped prefix: " << mappings_with_witness << "\n";
    cout << "already have a square in g(h6^2(a)): " << h2_with_witness << "\n";
    cout << "surviving g(h6^2(a)) but killed by h6^" << iterations << "(a): " << h2_survivors << "\n";
    return mappings_with_witness == 2985984 ? 0 : 1;
}
