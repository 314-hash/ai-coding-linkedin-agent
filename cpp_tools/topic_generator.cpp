#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>
#include <ctime>

using namespace std;

int main() {
    vector<string> topics = {
        "AI coding assistants for beginners",
        "How to use Cursor AI properly",
        "GitHub Copilot productivity tips",
        "Vibe coding workflow for small websites",
        "Building landing pages with AI",
        "Python automation using AI assistants",
        "Common mistakes beginners make with AI coding",
        "How AI helps non-coders build websites",
        "Best workflow for AI-generated web apps",
        "How to debug code with ChatGPT"
    };

    srand(static_cast<unsigned int>(time(0)));

    int index = rand() % topics.size();

    cout << "Generated Topic: " << topics[index] << endl;

    return 0;
}