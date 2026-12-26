// Query Name: stg_ev_sales (Disable Load: right-click -> uncheck "Enable load")
// Switches cleanly between Cleaned CSV (default) and MySQL (future).
let
    Source =
        if Text.Upper(p_SourceMode) = "MYSQL" then
            let
                MySqlConn = MySQL.Database(p_MySqlServer, p_MySqlDatabase, [ReturnSingleDatabase=true]),
                EvTable   = MySqlConn{[Schema=p_MySqlDatabase, Item="ev_sales"]}[Data]
            in
                EvTable
        else
            let
                CsvRaw      = Csv.Document(
                    File.Contents(p_CsvFilePath),
                    [Delimiter=",", Columns=9, Encoding=65001, QuoteStyle=QuoteStyle.None]
                ),
                PromotedHdr = Table.PromoteHeaders(CsvRaw, [PromoteAllScalars=true])
            in
                PromotedHdr,

    StandardColumns = Table.SelectColumns(
        Source,
        {
            "Year",
            "Month",
            "Date",
            "Vehicle_Class",
            "Vehicle_Category",
            "Vehicle_Type",
            "State",
            "EV_Sales_Quantity",
            "Month_Number"
        }
    ),

    TrimmedText = Table.TransformColumns(
        StandardColumns,
        {
            {"Month",            each Text.Lower(Text.Trim(Text.From(_))), type text},
            {"Vehicle_Class",    each Text.Trim(Text.From(_)), type text},
            {"Vehicle_Category", each Text.Trim(Text.From(_)), type text},
            {"Vehicle_Type",     each Text.Trim(Text.From(_)), type text},
            {"State",            each Text.Trim(Text.From(_)), type text}
        }
    ),

    TypedTable = Table.TransformColumnTypes(
        TrimmedText,
        {
            {"Year",              Int64.Type},
            {"Month",             type text},
            {"Date",              type date},
            {"Vehicle_Class",     type text},
            {"Vehicle_Category",  type text},
            {"Vehicle_Type",      type text},
            {"State",             type text},
            {"EV_Sales_Quantity", Int64.Type},
            {"Month_Number",      Int64.Type}
        },
        "en-US"
    )
in
    TypedTable
