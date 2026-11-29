class CommunityAnalyzer:
    def summarize(self, edges: list[dict]) -> dict:
        nodes = {edge["from"] for edge in edges} | {edge["to"] for edge in edges}
        return {"node_count": len(nodes), "edge_count": len(edges)}
