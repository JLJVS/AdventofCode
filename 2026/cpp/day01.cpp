#include <algorithm>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

namespace fs = std::filesystem;

// Reads the input for day 1: one int per line.
// Returns the ints in the order they appear in the file.
<<<<<<< Updated upstream
std::vector<int> read_input_day01(const fs::path& filepath){
    
    std::ifstream file(filepath);

    // ensure that the file exists
    if (!file){
        std::cerr << "could not open " << filepath << "\n";
        return {};
    }

    // read out the file

    std::vector<int> nums {};
    int n {};

    while (file >> n){
        nums.push_back(n);
    }

    return nums;
}

// Counts how often each id occurs.
// Returns a map from id to number of occurrences.
std::unordered_map<int, int> count_ids(const std::vector<int>& ids) {
    std::unordered_map<int, int> id_counts {};
    for (const auto& id: ids){
        id_counts[id]++;
    }
    return id_counts;
}

// Returns the three ids with the highest counts, most frequent first.
std::vector<int> find_top_three_ids(const std::unordered_map<int, int>& id_counts) {
    // TODO
}

=======
std::vector<int> read_input_day01(const fs::path& filepath);

>>>>>>> Stashed changes
int main(int argc, char* argv[]) {
    
    // Create the filepaths
    const fs::path here = fs::path(__FILE__).parent_path();
    const fs::path filepath = here.parent_path() / "data" / "day01_input.txt";
    const fs::path testpath = here.parent_path() / "test" / "day01_test.txt";

    std::vector<int> nums = read_input_day01(testpath);
    for (const auto& num: nums){
        std::cout << num << '\n';
    }
<<<<<<< Updated upstream
    std::unordered_map<int, int> id_counts = count_ids(nums);
    for (const auto& id: id_counts){
        std::cout << id << ", " << id_counts[id] <<  '\n';
    }
=======
>>>>>>> Stashed changes

    // TODO: read the input from argv[1] (and the test file from argv[2] if given)

    return 0;
}
