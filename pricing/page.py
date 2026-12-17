PAGE_CODE: str = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Pricing Chart</title>
<style>
    h2 { text-align: center; }
    body { font-family: sans-serif; background: #1e1e1e; color: #ddd; margin: 0 auto; max-width: 900px; padding: 16px; }
    .row { display: flex; align-items: center; gap: 12px; height: 40px; }
    .icon { width: 32px; height: 32px; object-fit: contain; flex-shrink: 0; }
    .name { width: 280px; flex-shrink: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .track { flex-grow: 1; }
    .bar { height: 18px; background: #4c78a8; border-radius: 3px; }
    .value { width: 110px; text-align: right; flex-shrink: 0; font-variant-numeric: tabular-nums; }
    .header { font-weight: bold; color: #aaa; border-bottom: 1px solid #444; position: sticky; top: 0; background: #1e1e1e; z-index: 3; }
    .icon-spacer { width: 32px; flex-shrink: 0; }
    .header .track { white-space: nowrap; }
    .hidden { display: none; }
    .toggle { text-align: center; margin-bottom: 12px; }
    .toggle button { background: #333; color: #ddd; border: 1px solid #555; padding: 6px 14px; cursor: pointer; }
    .toggle button.active { background: #4c78a8; color: white; }
    .category { margin-top: 16px; }
    .category-title { position: sticky; top: 41px; background: #1e1e1e; z-index: 2; color: #aaa; border-bottom: 1px solid #444; margin: 0; padding: 8px 0 4px 0; font-size: 1em; font-weight: bold; }
    .score, .price { width: 110px; text-align: right; flex-shrink: 0; font-variant-numeric: tabular-nums; }
</style>
</head>
<body>
<h2>__TITLE__</h2>
<div class="toggle">
    <button id="btn-score" class="active" onclick="setView('score')">All</button>
    <button id="btn-category" onclick="setView('category')">By category</button>
<div class="row header">
    <div class="icon-spacer"></div>
    <span class="name">Item</span>
    <div class="track">Logarithmic scale (tiers colored)</div>
    <span class="score">Score</span>
    <span class="price">Price (ex)</span>
</div>
<div id="by-score">
__ROWS__
</div>
<div id="by-category" class="hidden">
__CATEGORY_SECTIONS__
</div>
<script>
    function setView(view) {
        document.getElementById("by-score").classList.toggle("hidden", view !== "score");
        document.getElementById("by-category").classList.toggle("hidden", view !== "category");
        document.getElementById("btn-score").classList.toggle("active", view === "score");
        document.getElementById("btn-category").classList.toggle("active", view === "category");
    }
</script>
</body>
</html>
"""

if __name__ == "__main__":
    import chart

    chart.main()
