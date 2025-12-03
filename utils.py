import os
import datetime

def generate_html_report(results, report_dir="reports"):
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_file = os.path.join(report_dir, f"recon_report_{timestamp}.html")

    # Calculate stats
    total_urls = len(results)
    success_count = len([r for r in results if r.get('status') and 200 <= r.get('status') < 300])
    avg_time = 0
    if total_urls > 0:
        avg_time = sum(r.get('response_time', 0) for r in results) / total_urls

    html_template = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Recon Report</title>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
        <style>
            :root {{
                --bg-color: #f3f4f6;
                --card-bg: #ffffff;
                --text-primary: #111827;
                --text-secondary: #6b7280;
                --border-color: #e5e7eb;
                --primary-color: #2563eb;
                --success-color: #059669;
                --warning-color: #d97706;
                --danger-color: #dc2626;
            }}
            body {{
                font-family: 'Inter', sans-serif;
                background-color: var(--bg-color);
                color: var(--text-primary);
                margin: 0;
                padding: 0;
                line-height: 1.5;
            }}
            .container {{
                max-width: 1400px;
                margin: 0 auto;
                padding: 2rem;
            }}
            header {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 2rem;
            }}
            h1 {{
                font-size: 1.875rem;
                font-weight: 600;
                color: var(--text-primary);
                margin: 0;
            }}
            .meta-info {{
                color: var(--text-secondary);
                font-size: 0.875rem;
            }}
            
            /* Stats Cards */
            .stats-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 1rem;
                margin-bottom: 2rem;
            }}
            .stat-card {{
                background: var(--card-bg);
                padding: 1.5rem;
                border-radius: 0.5rem;
                box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
                border: 1px solid var(--border-color);
            }}
            .stat-label {{
                font-size: 0.875rem;
                color: var(--text-secondary);
                margin-bottom: 0.5rem;
            }}
            .stat-value {{
                font-size: 1.5rem;
                font-weight: 600;
                color: var(--text-primary);
            }}

            /* Table Styles */
            .table-container {{
                background: var(--card-bg);
                border-radius: 0.5rem;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
                overflow: hidden;
                border: 1px solid var(--border-color);
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                text-align: left;
            }}
            thead {{
                background-color: #f9fafb;
                border-bottom: 1px solid var(--border-color);
            }}
            th {{
                padding: 0.75rem 1.5rem;
                font-size: 0.75rem;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 0.05em;
                color: var(--text-secondary);
            }}
            td {{
                padding: 1rem 1.5rem;
                border-bottom: 1px solid var(--border-color);
                vertical-align: middle;
            }}
            tr:last-child td {{
                border-bottom: none;
            }}
            tr:hover {{
                background-color: #f9fafb;
            }}
            
            /* Thumbnails */
            .thumbnail-wrapper {{
                width: 160px;
                height: 90px;
                overflow: hidden;
                border-radius: 4px;
                border: 1px solid var(--border-color);
                position: relative;
                background-color: #eee;
            }}
            .thumbnail-wrapper img {{
                width: 100%;
                height: 100%;
                object-fit: cover;
                transition: transform 0.3s ease;
            }}
            .thumbnail-wrapper:hover img {{
                transform: scale(1.05);
            }}
            
            /* Links */
            a {{
                color: var(--primary-color);
                text-decoration: none;
                font-weight: 500;
            }}
            a:hover {{
                text-decoration: underline;
            }}
            
            /* Tags */
            .badge {{
                display: inline-flex;
                align-items: center;
                padding: 0.25rem 0.75rem;
                border-radius: 9999px;
                font-size: 0.75rem;
                font-weight: 500;
            }}
            .badge-login {{ background-color: #fff7ed; color: #c2410c; border: 1px solid #ffedd5; }}
            .badge-admin {{ background-color: #fef2f2; color: #b91c1c; border: 1px solid #fee2e2; }}
            .badge-dashboard {{ background-color: #eff6ff; color: #1d4ed8; border: 1px solid #dbeafe; }}
            .badge-default {{ background-color: #f3f4f6; color: #374151; border: 1px solid #e5e7eb; }}
            .badge-error {{ background-color: #fef2f2; color: #dc2626; border: 1px solid #fee2e2; }}
            .badge-general {{ background-color: #ecfdf5; color: #047857; border: 1px solid #d1fae5; }}
            .badge-unreachable {{ background-color: #f3f4f6; color: #6b7280; border: 1px solid #e5e7eb; }}

            .status-dot {{
                height: 8px;
                width: 8px;
                border-radius: 50%;
                display: inline-block;
                margin-right: 6px;
            }}
            .status-success {{ background-color: var(--success-color); }}
            .status-fail {{ background-color: var(--danger-color); }}
            
            .search-bar {{
                margin-bottom: 1.5rem;
            }}
            .search-input {{
                width: 100%;
                max-width: 400px;
                padding: 0.75rem 1rem;
                border: 1px solid var(--border-color);
                border-radius: 0.5rem;
                font-size: 0.875rem;
                outline: none;
                transition: border-color 0.2s;
            }}
            .search-input:focus {{
                border-color: var(--primary-color);
                box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
            }}
            .url-subtext {{
                display: block;
                font-size: 0.75rem;
                color: var(--text-secondary);
                margin-top: 4px;
                max-width: 300px;
                white-space: nowrap;
                overflow: hidden;
                text-overflow: ellipsis;
            }}
            .tech-specs {{
                font-size: 0.85rem;
                color: var(--text-secondary);
            }}
        </style>
        <script>
            function filterTable() {{
                var input, filter, table, tr, td, i, txtValue;
                input = document.getElementById("searchInput");
                filter = input.value.toUpperCase();
                table = document.getElementById("reconTable");
                tr = table.getElementsByTagName("tr");
                for (i = 0; i < tr.length; i++) {{
                    // Search in URL (col 1) and Classification (col 2)
                    tdUrl = tr[i].getElementsByTagName("td")[1];
                    tdClass = tr[i].getElementsByTagName("td")[2];
                    if (tdUrl || tdClass) {{
                        txtValueUrl = tdUrl.textContent || tdUrl.innerText;
                        txtValueClass = tdClass.textContent || tdClass.innerText;
                        if (txtValueUrl.toUpperCase().indexOf(filter) > -1 || txtValueClass.toUpperCase().indexOf(filter) > -1) {{
                            tr[i].style.display = "";
                        }} else {{
                            tr[i].style.display = "none";
                        }}
                    }}       
                }}
            }}
        </script>
    </head>
    <body>
        <div class="container">
            <header>
                <div>
                    <h1>Reconnaissance Report</h1>
                    <div class="meta-info">Generated on {datetime.datetime.now().strftime("%B %d, %Y at %H:%M")}</div>
                </div>
            </header>

            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-label">Total URLs</div>
                    <div class="stat-value">{total_urls}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Successful Scans</div>
                    <div class="stat-value">{success_count}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Avg Response Time</div>
                    <div class="stat-value">{avg_time:.0f}ms</div>
                </div>
            </div>

            <div class="search-bar">
                <input type="text" id="searchInput" class="search-input" placeholder="Search URLs, titles, or tags..." onkeyup="filterTable()">
            </div>

            <div class="table-container">
                <table id="reconTable">
                    <thead>
                        <tr>
                            <th width="180">Preview</th>
                            <th>Target Info</th>
                            <th>Classification</th>
                            <th>Tech Specs</th>
                        </tr>
                    </thead>
                    <tbody>
    """

    for res in results:
        url = res.get("url", "")
        title = res.get("title", "N/A")
        status = res.get("status", 0)
        size = res.get("html_size", 0)
        time_ms = res.get("response_time", 0)
        classification = res.get("classification", "Unknown")
        screenshot_path = res.get("screenshot_path", "")
        error = res.get("error")

        if screenshot_path:
            rel_screenshot_path = "../" + screenshot_path.replace("\\", "/")
        else:
            rel_screenshot_path = "#"

        status_dot_class = "status-success" if 200 <= status < 300 else "status-fail"
        
        badge_class = "badge-general"
        if "Login" in classification: badge_class = "badge-login"
        elif "Admin" in classification: badge_class = "badge-admin"
        elif "Dashboard" in classification: badge_class = "badge-dashboard"
        elif "Default" in classification: badge_class = "badge-default"
        elif "Error" in classification: badge_class = "badge-error"
        elif "Unreachable" in classification: badge_class = "badge-unreachable"

        row = f"""
            <tr>
                <td>
                    <div class="thumbnail-wrapper">
                        {f'<a href="{rel_screenshot_path}" target="_blank"><img src="{rel_screenshot_path}" alt="Screenshot"></a>' if screenshot_path else '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:#999;font-size:0.8rem;">No Image</div>'}
                    </div>
                </td>
                <td>
                    <a href="{url}" target="_blank">{url}</a>
                    <span class="url-subtext" title="{title}">{title}</span>
                    {f'<span class="url-subtext" style="color:var(--danger-color)">{error}</span>' if error else ''}
                </td>
                <td><span class="badge {badge_class}">{classification}</span></td>
                <td>
                    <div class="tech-specs">
                        <div><span class="status-dot {status_dot_class}"></span>Status: <strong>{status}</strong></div>
                        <div>Size: {size:,} bytes</div>
                        <div>Time: {time_ms}ms</div>
                    </div>
                </td>
            </tr>
        """
        html_template += row

    html_template += """
                    </tbody>
                </table>
            </div>
        </div>
    </body>
    </html>
    """

    with open(report_file, "w", encoding="utf-8") as f:
        f.write(html_template)
    
    return report_file
