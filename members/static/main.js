// Auto-rotate carousel every 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    var myCarousel = document.querySelector('#insuranceCarousel');
    if (myCarousel && window.bootstrap && window.bootstrap.Carousel) {
        var carousel = new bootstrap.Carousel(myCarousel, {
            interval: 5000,
            wrap: true
        });
    }
});

// AJAX search for insurance plans (returns JSON from /search/)
document.addEventListener('DOMContentLoaded', function() {
    console.log('plan search script loaded');
    var input = document.getElementById('plan-search-input');
    var btn = document.getElementById('plan-search-button');
    var resultsBox = document.getElementById('search-results');
    if (!input || !btn || !resultsBox) return;

    function renderResults(items) {
        if (!items || items.length === 0) {
            resultsBox.innerHTML = '<div class="alert alert-light">No results found</div>';
            return;
        }
        var html = '<div class="list-group">';
        items.forEach(function(it) {
            // Build image URL from returned `image` field (stored as relative path like "images/...")
            var imgUrl = '';
            if (it.image) {
                var imgPath = it.image.replace(/^\/+/, '');
                imgUrl = window.location.origin + '/static/' + imgPath;
            }
            var detailUrl = '#';
            if (it.id && String(it.id).indexOf('static-') !== 0) {
                detailUrl = window.location.origin + '/policy/' + it.id + '/';
            }
            html += '<a href="' + detailUrl + '" class="list-group-item list-group-item-action d-flex align-items-start">'
                + (imgUrl ? '<img src="' + imgUrl + '" style="width:64px;height:64px;object-fit:cover;border-radius:6px;margin-right:12px;" alt="">' : '')
                + '<div>'
                + '<div class="fw-bold">' + (it.name || '') + '</div>'
                + '<div class="small text-muted">' + (it.description || '') + '</div>'
                + '</div>'
                + '</a>';
        });
        html += '</div>';
        resultsBox.innerHTML = html;
    }

    var timeout = null;
    function doSearch() {
        var q = input.value.trim();
        if (!q) {
            resultsBox.innerHTML = '';
            return;
        }
        var url = window.location.origin + '/search/?q=' + encodeURIComponent(q);
        console.log('Searching:', url);
        fetch(url, {
            method: 'GET',
            headers: { 'Accept': 'application/json' }
        })
        .then(function(r) {
            if (!r.ok) throw new Error('Network response was not ok ' + r.status);
            return r.json();
        })
        .then(function(data) { renderResults(data.results || []); })
        .catch(function() { resultsBox.innerHTML = '<div class="alert alert-danger">Search failed</div>'; });
    }

    input.addEventListener('input', function() {
        clearTimeout(timeout);
        timeout = setTimeout(doSearch, 300);
    });

    btn.addEventListener('click', doSearch);
});

    // Fetch search status (DB/backend) and display on the page
    document.addEventListener('DOMContentLoaded', function() {
        var statusEl = document.getElementById('search-status');
        if (!statusEl) return;
        var url = window.location.origin + '/search/status/';
        fetch(url, { method: 'GET', headers: { 'Accept': 'application/json' } })
            .then(function(r) {
                if (!r.ok) throw new Error('Status request failed ' + r.status);
                return r.json();
            })
            .then(function(data) {
                if (data && data.ok) {
                    statusEl.innerHTML = '<span class="badge bg-success">DB OK: ' + data.policy_count + ' plans</span>';
                } else {
                    statusEl.innerHTML = '<span class="badge bg-danger">Search status error</span>';
                }
            })
            .catch(function() {
                statusEl.innerHTML = '<span class="badge bg-warning text-dark">Status unreachable</span>';
            });
    });


