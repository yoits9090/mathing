#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>

using namespace std;

static const array<string, 6> H = {"ace", "adf", "bdf", "bdc", "afe", "bce"};
static const string LETTERS = "abcdef";

static set<string> factors(const string& w, size_t k) {
    set<string> out;
    for (size_t i = 0; i + k <= w.size(); ++i) out.insert(w.substr(i, k));
    return out;
}

static vector<string> exact_source_factors(size_t k) {
    set<char> reachable{'a'};
    for (;;) {
        set<char> next = reachable;
        for (char x : reachable)
            for (char y : H[x - 'a']) next.insert(y);
        if (next == reachable) break;
        reachable.swap(next);
    }
    set<string> pairs;
    for (char x : reachable)
        for (size_t i = 0; i + 1 < H[x - 'a'].size(); ++i)
            pairs.insert(H[x - 'a'].substr(i, 2));
    for (;;) {
        set<string> next = pairs;
        for (const string& xy : pairs)
            next.insert(string(1, H[xy[0] - 'a'].back()) + H[xy[1] - 'a'].front());
        if (next == pairs) break;
        pairs.swap(next);
    }
    set<string> f4;
    for (const string& xy : pairs) {
        const string image = H[xy[0] - 'a'] + H[xy[1] - 'a'];
        const auto local = factors(image, 4);
        f4.insert(local.begin(), local.end());
    }
    if (k == 4) return vector<string>(f4.begin(), f4.end());
    set<string> fk;
    for (const string& u : f4) {
        string image;
        for (char x : u) image += H[x - 'a'];
        const auto local = factors(image, k);
        fk.insert(local.begin(), local.end());
    }
    return vector<string>(fk.begin(), fk.end());
}

static bool has_short_abelian_square(const string& w) {
    for (int p = 2; p <= 5; ++p) {
        for (int i = 0; i + 2 * p <= static_cast<int>(w.size()); ++i) {
            array<int, 3> left{}, right{};
            for (int j = 0; j < p; ++j) {
                ++left[w[i + j] - '0'];
                ++right[w[i + p + j] - '0'];
            }
            if (left == right) return true;
        }
    }
    return false;
}

int main() {
    const vector<string> f10 = exact_source_factors(10);
    vector<string> domain;
    for (char x = '0'; x <= '2'; ++x) domain.emplace_back(1, x);
    for (char x = '0'; x <= '2'; ++x)
        for (char y = '0'; y <= '2'; ++y)
            domain.push_back(string(1, x) + y);

    set<string> survivors;
    uint64_t rejected = 0;
    for (uint32_t code = 0; code < 2985984u; ++code) { // 12^6
        uint32_t n = code;
        array<string, 6> image;
        for (int x = 0; x < 6; ++x) {
            image[x] = domain[n % 12];
            n /= 12;
        }
        bool safe = true;
        for (const string& source : f10) {
            string out;
            out.reserve(20);
            for (char x : source) out += image[x - 'a'];
            if (has_short_abelian_square(out)) {
                safe = false;
                ++rejected;
                break;
            }
        }
        if (safe) {
            string row;
            for (int x = 0; x < 6; ++x) {
                if (x) row += '\t';
                row += image[x];
            }
            survivors.insert(row);
        }
    }

    cout << "exact h6 source-factor counts: |F2|=" << 14
         << " |F4|=" << exact_source_factors(4).size()
         << " |F10|=" << f10.size() << "\n";
    cout << "nonuniform length-1-or-2 codings checked: 2985984\n";
    cout << "codings rejected by a period-2..5 square: " << rejected << "\n";
    cout << "locally safe codings: " << survivors.size() << "\n";

    ofstream out("h6_nonuniform_len12_survivors.tsv");
    out << "a\tb\tc\td\te\tf\n";
    for (const string& row : survivors) out << row << '\n';
}
