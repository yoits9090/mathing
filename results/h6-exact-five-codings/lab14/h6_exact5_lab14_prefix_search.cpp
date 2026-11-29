#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using namespace std;

static const array<string, 6> H = {"ace", "adf", "bdf", "bdc", "afe", "bce"};
static const array<char, 3> SHORT_POSITIONS = {'a', 'b', 'c'};

struct ProfileCounts {
    uint64_t total = 0;
    uint64_t local_k3 = 0;
    uint64_t k2_to_k5 = 0;
    uint64_t k6_plus = 0;
    uint64_t unresolved = 0;
};

static int first_square_period(const string& w, int* out_start) {
    array<array<int, 3>, 82> pref{};
    for (size_t i = 0; i < w.size(); ++i) {
        pref[i + 1] = pref[i];
        ++pref[i + 1][w[i] - '0'];
    }
    const int max_period = min(100, static_cast<int>(w.size()) / 2);
    for (int p = 2; p <= max_period; ++p) {
        for (int start = 0; start + 2 * p <= static_cast<int>(w.size()); ++start) {
            bool equal = true;
            for (int c = 0; c < 3; ++c) {
                if (pref[start + p][c] - pref[start][c] !=
                    pref[start + 2 * p][c] - pref[start + p][c]) {
                    equal = false;
                    break;
                }
            }
            if (equal) {
                *out_start = start;
                return p;
            }
        }
    }
    return 0;
}

int main() {
    string source = "a";
    for (int n = 0; n < 3; ++n) {
        string next;
        next.reserve(source.size() * 3);
        for (char x : source) next += H[x - 'a'];
        source.swap(next);
    }
    if (source != "acebdfafeadfbdcbceacebceafe") return 2;

    array<string, 27> long_domain;
    array<array<int, 3>, 27> long_sig{};
    for (int value = 0; value < 27; ++value) {
        long_domain[value] = string{char('0' + value / 9),
                                    char('0' + (value / 3) % 3),
                                    char('0' + value % 3)};
        for (char c : long_domain[value]) ++long_sig[value][c - '0'];
    }
    array<string, 12> short_domain;
    int short_index = 0;
    for (char c = '0'; c <= '2'; ++c) short_domain[short_index++] = string(1, c);
    for (char a = '0'; a <= '2'; ++a)
        for (char b = '0'; b <= '2'; ++b)
            short_domain[short_index++] = string(1, a) + b;

    vector<pair<char, char>> source_edges;
    for (size_t i = 0; i + 1 < source.size(); ++i) {
        char a = min(source[i], source[i + 1]);
        char b = max(source[i], source[i + 1]);
        if (find(source_edges.begin(), source_edges.end(), make_pair(a, b)) == source_edges.end())
            source_edges.emplace_back(a, b);
    }
    auto is_edge = [&](char a, char b) {
        if (a > b) swap(a, b);
        return find(source_edges.begin(), source_edges.end(), make_pair(a, b)) != source_edges.end();
    };

    const uint64_t per_profile = 12ull * 27ull * 27ull * 27ull * 27ull * 27ull;
    const uint64_t total_domain = 3ull * per_profile;
    uint64_t tested = 0;
    uint64_t next_progress = 10'000'000ull;
    array<ProfileCounts, 3> all_counts{};

    ofstream large("h6_exact5_lab14_h3_large_witnesses.tsv");
    large << "short_position\ta\tb\tc\td\te\tf\tperiod\tstart\tfactor\n";
    ofstream unresolved("h6_exact5_lab14_h3_unresolved.tsv");
    unresolved << "short_position\ta\tb\tc\td\te\tf\n";
    ofstream summary("h6_exact5_lab14_h3_summary.tsv");
    summary << "short_position\ttotal\tlocal_K3\tfirst_K2_to_K5\tfirst_K6_plus\tunresolved\n";

    for (size_t profile = 0; profile < SHORT_POSITIONS.size(); ++profile) {
        const char short_letter = SHORT_POSITIONS[profile];
        string long_letters;
        for (char c = 'a'; c <= 'f'; ++c)
            if (c != short_letter) long_letters.push_back(c);
        vector<pair<int, int>> long_edges;
        for (int i = 0; i < 5; ++i)
            for (int j = i + 1; j < 5; ++j)
                if (is_edge(long_letters[i], long_letters[j])) long_edges.emplace_back(i, j);

        array<int, 5> ids{};
        array<string, 6> g;
        ProfileCounts counts;
        for (uint32_t assignment_code = 0; assignment_code < 27u * 27u * 27u * 27u * 27u;
             ++assignment_code) {
            uint32_t code = assignment_code;
            for (int i = 4; i >= 0; --i) {
                ids[i] = static_cast<int>(code % 27u);
                code /= 27u;
            }
            bool safe_long = true;
            for (const auto& edge : long_edges)
                if (long_sig[ids[edge.first]] == long_sig[ids[edge.second]]) {
                    safe_long = false;
                    break;
                }
            for (int i = 0; i < 5; ++i) g[long_letters[i] - 'a'] = long_domain[ids[i]];

            if (!safe_long) {
                counts.local_k3 += 12;
                counts.total += 12;
                tested += 12;
            } else {
                for (const string& short_image : short_domain) {
                    g[short_letter - 'a'] = short_image;
                    string mapped;
                    mapped.reserve(81);
                    for (char c : source) mapped += g[c - 'a'];
                    ++counts.total;
                    ++tested;
                    int start = -1;
                    const int period = first_square_period(mapped, &start);
                    if (period == 0) {
                        ++counts.unresolved;
                        unresolved << short_letter;
                        for (const string& image : g) unresolved << '\t' << image;
                        unresolved << '\n';
                    } else if (period <= 5) {
                        ++counts.k2_to_k5;
                    } else {
                        ++counts.k6_plus;
                        const string factor = mapped.substr(start, 2 * period);
                        large << short_letter;
                        for (const string& image : g) large << '\t' << image;
                        large << '\t' << period << '\t' << start << '\t' << factor << '\n';
                    }
                }
            }

            while (tested >= next_progress) {
                cerr << "tested=" << tested << "/" << total_domain << " large="
                     << all_counts[0].k6_plus + all_counts[1].k6_plus + all_counts[2].k6_plus
                        + counts.k6_plus << " unresolved=" << counts.unresolved << "\n";
                next_progress += 10'000'000ull;
            }
        }
        all_counts[profile] = counts;
        cout << "short=" << short_letter << " long_positions=" << long_letters
             << " total=" << counts.total << " local_K3=" << counts.local_k3
             << " first_K2_to_K5=" << counts.k2_to_k5
             << " first_K6_plus=" << counts.k6_plus
             << " unresolved=" << counts.unresolved << "\n";
        summary << short_letter << '\t' << counts.total << '\t' << counts.local_k3 << '\t'
                << counts.k2_to_k5 << '\t' << counts.k6_plus << '\t' << counts.unresolved << '\n';
    }

    uint64_t sum_total = 0, sum_k3 = 0, sum_small = 0, sum_large = 0, sum_unresolved = 0;
    for (const auto& c : all_counts) {
        sum_total += c.total;
        sum_k3 += c.local_k3;
        sum_small += c.k2_to_k5;
        sum_large += c.k6_plus;
        sum_unresolved += c.unresolved;
    }
    cout << "source prefix h6^3(a): " << source << "\n";
    cout << "owned profiles: short positions a,b,c; maps=" << sum_total << "\n";
    cout << "local adjacent-long K=3 witnesses: " << sum_k3 << "\n";
    cout << "first K=2..5 witnesses after local pruning: " << sum_small << "\n";
    cout << "first K=6..100 witnesses: " << sum_large << "\n";
    cout << "unresolved after checking all feasible half-lengths: " << sum_unresolved << "\n";
    return sum_total == total_domain && sum_k3 == 346'752'684ull && sum_unresolved == 0 ? 0 : 1;
}
