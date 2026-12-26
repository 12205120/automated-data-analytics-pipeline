// Query Name: Dim_Vehicle (Conformed 73-row Vehicle Hierarchy Dimension)
// Strict hierarchy: Vehicle_Category (5) -> Vehicle_Type (12) -> Vehicle_Class (73)
// Avoids unnecessary snowflaking while preserving raw source keys for lineage.
let
    Source     = stg_ev_sales,
    Grouped    = Table.Group(
        Source,
        {"Vehicle_Category", "Vehicle_Type", "Vehicle_Class"},
        {{"Lifetime_EV_Sales", each List.Sum([EV_Sales_Quantity]), Int64.Type}}
    ),
    Sorted     = Table.Sort(
        Grouped,
        {
            {"Vehicle_Category", Order.Ascending},
            {"Vehicle_Type", Order.Ascending},
            {"Vehicle_Class", Order.Ascending}
        }
    ),
    RenamedRaw = Table.RenameColumns(
        Sorted,
        {
            {"Vehicle_Type",  "Vehicle_Type_Raw"},
            {"Vehicle_Class", "Vehicle_Class_Raw"}
        }
    ),
    AddKey     = Table.AddIndexColumn(RenamedRaw, "Vehicle_Key", 1, 1, Int64.Type),

    AddTypeDisplay = Table.AddColumn(
        AddKey,
        "Vehicle_Type_Display",
        each Text.Proper(Text.Replace([Vehicle_Type_Raw], "_", " ")),
        type text
    ),

    AddClassDisplay = Table.AddColumn(
        AddTypeDisplay,
        "Vehicle_Class_Display",
        each
            let
                raw = [Vehicle_Class_Raw],
                fixed =
                    if raw = "snorked ladders" then "Snorkel Ladders"
                    else if raw = "e-rickshaw(p)" then "E-Rickshaw (Passenger)"
                    else if raw = "e-rickshaw with cart (g)" then "E-Rickshaw with Cart (Goods)"
                    else if raw = "m-cycle/scooter" then "M-Cycle / Scooter"
                    else if raw = "m-cycle/scooter-with side car" then "M-Cycle / Scooter (Side Car)"
                    else if raw = "motor cycle/scooter-sidecar(t)" then "Motorcycle / Scooter Sidecar (T)"
                    else if raw = "tractor-trolley(commercial)" then "Tractor-Trolley (Commercial)"
                    else if raw = "excavator (nt)" then "Excavator (Non-Transport)"
                    else Text.Proper(Text.Replace(raw, " / ", "/"))
            in
                fixed,
        type text
    ),

    AddIsCore = Table.AddColumn(
        AddClassDisplay,
        "Is_Core_Category",
        each [Vehicle_Category] <> "Others",
        type logical
    ),

    AddHasSold = Table.AddColumn(
        AddIsCore,
        "Has_Ever_Sold",
        each [Lifetime_EV_Sales] > 0,
        type logical
    ),

    AddCatSort = Table.AddColumn(
        AddHasSold,
        "Category_Sort_Order",
        each
            if [Vehicle_Category] = "2-Wheelers" then 1
            else if [Vehicle_Category] = "3-Wheelers" then 2
            else if [Vehicle_Category] = "4-Wheelers" then 3
            else if [Vehicle_Category] = "Bus" then 4
            else 5,
        Int64.Type
    ),

    RemovedTemp = Table.RemoveColumns(AddCatSort, {"Lifetime_EV_Sales"}),
    Reordered   = Table.ReorderColumns(
        RemovedTemp,
        {
            "Vehicle_Key",
            "Vehicle_Category",
            "Category_Sort_Order",
            "Vehicle_Type_Raw",
            "Vehicle_Type_Display",
            "Vehicle_Class_Raw",
            "Vehicle_Class_Display",
            "Is_Core_Category",
            "Has_Ever_Sold"
        }
    )
in
    Reordered
