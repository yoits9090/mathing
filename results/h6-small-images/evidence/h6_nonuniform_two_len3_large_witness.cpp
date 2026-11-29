#include <array>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

using namespace std;
static const array<string, 6> H = {"ace", "adf", "bdf", "bdc", "afe", "bce"};

static vector<string> split_tsv(const string& line) {
    vector<string> fields;
    size_t start = 0;
    for (;;) {
        size_t end = line.find('\t', start);
        if (end == string::npos) { fields.push_back(line.substr(start)); break; }
        fields.push_back(line.substr(start, end - start));
        start = end + 1;
    }
    return fields;
}

int main() {
    string source = "a";
    for (int n = 0; n < 6; ++n) {
        string next;
        next.reserve(source.size() * 3);
        for (char x : source) next += H[x - 'a'];
        source.swap(next);
    }

    ifstream in("h6_nonuniform_two_len3_h6_survivors.tsv");
    string line;
    const vector<string> header = split_tsv((getline(in, line), line));
    ofstream cert("h6_nonuniform_two_len3_large_witnesses.tsv");
    cert << "long_letter_1\tlong_letter_2\ta\tb\tc\td\te\tf\tperiod\tstart\tfactor\n";
    size_t candidates = 0, resolved = 0;
    vector<string> unresolved;
    while (getline(in, line)) {
        if (line.empty()) continue;
        const auto row = split_tsv(line);
        if (row.size() != header.size()) return 2;
        const int long1 = stoi(row[0]), long2 = stoi(row[1]);
        array<string, 6> g;
        for (int x = 0; x < 6; ++x) g[x] = row[x + 2];
        string out;
        for (char x : source) out += g[x - 'a'];
        vector<array<int, 3>> pref(out.size() + 1);
        pref[0] = {0, 0, 0};
        for (size_t i = 0; i < out.size(); ++i) {
            pref[i + 1] = pref[i];
            ++pref[i + 1][out[i] - '0'];
        }
        ++candidates;
        bool found = false;
        for (int p = 6; p <= 100 && 2 * p <= static_cast<int>(out.size()) && !found; ++p) {
            for (int i = 0; i + 2 * p <= static_cast<int>(out.size()); ++i) {
                bool equal = true;
                for (int c = 0; c < 3; ++c) {
                    if (pref[i + p][c] - pref[i][c] !=
                        pref[i + 2 * p][c] - pref[i + p][c]) {
                        equal = false;
                        break;
                    }
                }
                if (equal) {
                    ++resolved;
                    cert << long1 << '\t' << long2;
                    for (const string& image : g) cert << '\t' << image;
                    cert << '\t' << p << '\t' << i << '\t' << out.substr(i, 2 * p) << '\n';
                    found = true;
                    break;
                }
            }
        }
        if (!found) {
            string key = to_string(long1) + " " + to_string(long2);
            for (const string& image : g) key += " " + image;
            unresolved.push_back(key);
        }
    }
    cout << "source prefix: h6^6(a), length " << source.size() << "\n";
    cout << "candidate maps: " << candidates << "\n";
    cout << "with explicit abelian square of half-length 6..100: " << resolved << "\n";
    cout << "unresolved: " << unresolved.size() << "\n";
    for (const string& row : unresolved) cout << row << "\n";
    return unresolved.empty() ? 0 : 1;
}
