// Query Name: Fact_EV_Sales (96,845 rows | grain: Date x State_Key x Vehicle_Key)
let
    Source      = stg_ev_sales,

    JoinGeo     = Table.NestedJoin(Source, {"State"}, Dim_Geography, {"State_Raw"}, "Geo", JoinKind.LeftOuter),
    ExpandGeo   = Table.ExpandTableColumn(JoinGeo, "Geo", {"State_Key"}, {"State_Key"}),

    JoinVeh     = Table.NestedJoin(ExpandGeo, {"Vehicle_Category", "Vehicle_Type", "Vehicle_Class"}, Dim_Vehicle, {"Vehicle_Category", "Vehicle_Type_Raw", "Vehicle_Class_Raw"}, "Veh", JoinKind.LeftOuter),
    ExpandVeh   = Table.ExpandTableColumn(JoinVeh, "Veh", {"Vehicle_Key"}, {"Vehicle_Key"}),

    AddPositive = Table.AddColumn(ExpandVeh, "Is_Positive_Sale", each if [EV_Sales_Quantity] > 0 then 1 else 0, Int64.Type),

    FactColumns = Table.SelectColumns(
        AddPositive,
        {"Date", "State_Key", "Vehicle_Key", "EV_Sales_Quantity", "Is_Positive_Sale"}
    ),

    TypedFact   = Table.TransformColumnTypes(
        FactColumns,
        {
            {"Date",              type date},
            {"State_Key",         Int64.Type},
            {"Vehicle_Key",       Int64.Type},
            {"EV_Sales_Quantity", Int64.Type},
            {"Is_Positive_Sale",  Int64.Type}
        }
    )
in
    TypedFact
