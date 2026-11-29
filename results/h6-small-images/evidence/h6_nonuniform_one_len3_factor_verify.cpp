#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>

using namespace std;

static const array<string, 6> H = {"ace", "adf", "bdf", "bdc", "afe", "bce"};

static set<string> factors(const string& w, size_t k) {
    set<string> out;
    for (size_t i = 0; i + k <= w.size(); ++i) out.insert(w.substr(i, k));
    return out;
}

static vector<string> exact_source_factors(size_t k, size_t& n2, size_t& n4) {
    set<char> reachable{'a'};
    for (;;) {
        set<char> next = reachable;
        for (char x : reachable)
            for (char y : H[x - 'a']) next.insert(y);
        if (next == reachable) break;
        reachable.swap(next);
    }
    set<string> f2;
    for (char x : reachable)
        for (size_t i = 0; i + 1 < H[x - 'a'].size(); ++i)
            f2.insert(H[x - 'a'].substr(i, 2));
    for (;;) {
        set<string> next = f2;
        for (const string& xy : f2)
            next.insert(string(1, H[xy[0] - 'a'].back()) + H[xy[1] - 'a'].front());
        if (next == f2) break;
        f2.swap(next);
    }
    n2 = f2.size();

    set<string> f4;
    for (const string& xy : f2) {
        const auto local = factors(H[xy[0] - 'a'] + H[xy[1] - 'a'], 4);
        f4.insert(local.begin(), local.end());
    }
    n4 = f4.size();

    set<string> fk;
    for (const string& u : f4) {
        string image;
        for (char x : u) image += H[x - 'a'];
        const auto local = factors(image, k);
        fk.insert(local.begin(), local.end());
    }
    return vector<string>(fk.begin(), fk.end());
}

static bool first_short_abelian_square(const string& w, int& period,
                                      int& start, string& square) {
    for (int p = 2; p <= 5; ++p) {
        for (int i = 0; i + 2 * p <= static_cast<int>(w.size()); ++i) {
            array<int, 3> left{}, right{};
            for (int j = 0; j < p; ++j) {
                ++left[w[i + j] - '0'];
                ++right[w[i + p + j] - '0'];
            }
            if (left == right) {
                period = p;
                start = i;
                square = w.substr(i, 2 * p);
                return true;
            }
        }
    }
    return false;
}

static string key(int long_letter, const array<string, 6>& g) {
    string out = to_string(long_letter);
    for (const string& x : g) out += '\t' + x;
    return out;
}

int main() {
    size_t n2 = 0, n4 = 0;
    const vector<string> f10 = exact_source_factors(10, n2, n4);
    ifstream in("h6_nonuniform_one_len3_survivors.tsv");
    string line;
    getline(in, line);
    set<string> prefix_survivors;
    while (getline(in, line)) if (!line.empty()) prefix_survivors.insert(line);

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

    set<string> observed, matched;
    ofstream cert("h6_nonuniform_one_len3_f10_witnesses.tsv");
    cert << "long_letter\ta\tb\tc\td\te\tf\tsource_factor\tperiod\tstart\tfactor\n";
    uint64_t tested = 0;
    for (int long_letter = 0; long_letter < 6; ++long_letter) {
        for (int long_image = 0; long_image < 27; ++long_image) {
            for (uint32_t short_code = 0; short_code < 248832u; ++short_code) {
                uint32_t n = short_code;
                array<string, 6> g;
                for (int x = 0; x < 6; ++x) {
                    if (x == long_letter) g[x] = long_domain[long_image];
                    else { g[x] = short_domain[n % 12]; n /= 12; }
                }
                ++tested;
                bool safe = true;
                for (const string& source : f10) {
                    string out;
                    out.reserve(30);
                    for (char x : source) out += g[x - 'a'];
                    int period = 0, start = 0;
                    string square;
                    if (first_short_abelian_square(out, period, start, square)) {
                        safe = false;
                        const string map_key = key(long_letter, g);
                        if (prefix_survivors.count(map_key)) {
                            matched.insert(map_key);
                            cert << long_letter;
                            for (const string& image : g) cert << '\t' << image;
                            cert << '\t' << source << '\t' << period << '\t'
                                 << start << '\t' << square << '\n';
                        }
                        break;
                    }
                }
                if (safe) observed.insert(key(long_letter, g));
            }
        }
    }

    cout << "exact source-factor counts: |F2|=" << n2 << " |F4|=" << n4
         << " |F10|=" << f10.size() << "\n";
    cout << "exactly-one-length-3 morphisms checked: " << tested << "\n";
    cout << "source-factor locally safe mappings: " << observed.size() << "\n";
    cout << "h6^3-prefix survivors killed by a sourced F10 witness: "
         << matched.size() << " / " << prefix_survivors.size() << "\n";
    if (!observed.empty() || matched != prefix_survivors) return 1;
}
