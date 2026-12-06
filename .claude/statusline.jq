def h: if . >= 1e6 then "\(. / 1e5 | round / 10)M" elif . >= 1e3 then "\(. / 100 | round / 10)K" else tostring end;
def dur: ([. - now, 0] | max | floor) as $s
  | if $s >= 86400 then "\($s / 86400 | floor)d\($s % 86400 / 3600 | floor)h"
    elif $s >= 3600 then "\($s / 3600 | floor)h\($s % 3600 / 60 | floor)m" else "\($s / 60 | floor)m" end;
"\(.model.display_name)\(if .effort.level then " (\(.effort.level))" else "" end)"
+ " | \(.context_window.total_input_tokens // 0 | h)"
+ " | $\(.cost.total_cost_usd // 0 | . * 100 | round / 100)"
+ (.rate_limits.seven_day | if .used_percentage then " | 7d \(.used_percentage | round)%\(if .resets_at then " ↻ \(.resets_at | dur)" else "" end)" else "" end)
+ (.rate_limits.five_hour | if .used_percentage then " | 5h \(.used_percentage | round)%\(if .resets_at then " ↻ \(.resets_at | dur)" else "" end)" else "" end)
+ (if .session_name then " | « " + (.session_name | if length > 40 then .[:39] + "…" else . end) + " »" else "" end)
