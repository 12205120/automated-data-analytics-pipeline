// ============================================================================
// POWER QUERY PARAMETERS — Create these in Power BI Desktop:
// Home -> Transform data -> Manage Parameters -> New Parameter
// ============================================================================

// Parameter 1: p_SourceMode (Text, Suggested Values: List {"CSV", "MySQL"})
"CSV" meta [IsParameterQuery=true, List={"CSV", "MySQL"}, DefaultValue="CSV", Type="Text", IsParameterQueryRequired=true]

// Parameter 2: p_CsvFilePath (Text)
"C:\Dell\Automated-Data-Analytics-Pipeline\Data\processed\india_ev_sales_cleaned.csv" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]

// Parameter 3: p_MySqlServer (Text) — used when p_SourceMode = "MySQL"
"127.0.0.1:3306" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]

// Parameter 4: p_MySqlDatabase (Text) — used when p_SourceMode = "MySQL"
"ev_analytics" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]
