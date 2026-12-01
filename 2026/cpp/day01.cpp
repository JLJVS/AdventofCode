#include <vector>
#include <string>

namespace fs = std::filesystem;

// Reads one int per line.
std::vector<int> read_input_day01(const fs::path& filepath);

// Counts how often each id occurs.
std::unordered_map<int, int> count_ids(const std::vector<int>& ids);

// The three ids with the highest / lowest counts.
std::vector<int> find_top_three_ids(const std::vector<int>& ids);
std::vector<int> find_least_three_ids(const std::vector<int>& ids);

std::int64_t day01_part1(const fs::path& filepath);
std::int64_t day01_part2(const fs::path& filepath);

int main(int argc, char* argv[]) {
    if (argc < 2) {
        std::cerr << "usage: " << argv[0] << " input_file [test_file]\n";
        return 1;
    }
    // TODO: run the tests on argv[2] if given, then both parts on argv[1]
}