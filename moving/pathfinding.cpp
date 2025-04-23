#include <vector>
#include <fstream>
#include <thread>
#include <iostream>
#include <queue>
#include <algorithm>
using namespace std;

vector<vector<int>> graph;
vector<vector<int>> map;

bool can_add(int i, int j, int n, int m){
    return (! (i < 0 || i >= n || j < 0 || j >= m || map[i][j] == 0));
}

vector<int> add_children(int i, int j, int n, int m){
    vector<int> children;
    if (map[i][j] == 0) return children;
    if (can_add(i - 1, j, n, m)) children.push_back(j + (i - 1) * m);
    if (can_add(i + 1, j, n, m)) children.push_back(j + (i + 1) * m);
    if (can_add(i, j - 1, n, m)) children.push_back(j - 1 + i * m);
    if (can_add(i, j + 1, n, m)) children.push_back(j + 1 + i * m);
    if (can_add(i - 1, j - 1, n, m) && map[i][j - 1] && map[i - 1][j]) children.push_back(j - 1 + (i - 1) * m);
    if (can_add(i + 1, j - 1, n, m) && map[i][j - 1] && map[i + 1][j]) children.push_back(j - 1 + (i + 1) * m);
    if (can_add(i - 1, j + 1, n, m) && map[i][j + 1] && map[i - 1][j]) children.push_back(j + 1 + (i - 1) * m);
    if (can_add(i + 1, j + 1, n, m) && map[i][j + 1] && map[i + 1][j]) children.push_back(j + 1 + (i + 1) * m);
    return children;
}

void create_graph(){
    map.clear();
    graph.clear();
    ifstream ifile("./passability_map.txt");
    
    int n, m; // n - строк; m - столбцов
    ifile >> n >> m;
    graph.resize(n*m);

    map.resize(n, vector<int>(m));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            ifile >> map[i][j];
    ifile.close();
    
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            graph[j + i * m] = add_children(i, j, n, m); 
}

vector<int> bfs(int start, int finish, int n, int m){
    vector<int> used(n * m), distance(n * m, n * m);
    queue<int> q;
    q.push(start);
	used[start] = 1;
	distance[start] = 0;
	while (q.size() > 0) {
		int v = q.front();
		q.pop();
		for (auto u : graph[v]) {
			if (used[u])
				continue;
			q.push(u);
			used[u] = 1;
			distance[u] = distance[v] + 1;
		}
	}
	if (distance[finish] != n * m) {
		vector<int> ans;
		if (distance[finish] != 0) {
			ans.push_back(finish);
			for (int i = distance[finish]; i > 0; i--) {
				for (auto u : graph[finish])
					if (distance[u] == distance[finish] - 1) {
						finish = u;
						break;
					}
				ans.push_back(finish);
			}
		}
        reverse(ans.begin(), ans.end());
        return ans;
	}
	else
		return {-1};
}

int main(){
    create_graph();
    vector<int> gg = bfs(6, 1, 4, 3);
    for (auto u : gg) cout << u << endl;
    return 0;
}