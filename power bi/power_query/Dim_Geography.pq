// Query Name: Dim_Geography (34 Indian States & Union Territories)
// Telangana and Lakshadweep are absent from the source dataset.
let
    Source      = stg_ev_sales,
    StateOnly   = Table.SelectColumns(Source, {"State"}),
    DistinctSt  = Table.Distinct(StateOnly),
    SortedSt    = Table.Sort(DistinctSt, {{"State", Order.Ascending}}),
    RenamedRaw  = Table.RenameColumns(SortedSt, {{"State", "State_Raw"}}),
    AddKey      = Table.AddIndexColumn(RenamedRaw, "State_Key", 1, 1, Int64.Type),

    RegionMap = [
        #"Andaman & Nicobar Island" = "Islands / UT",
        #"Andhra Pradesh"           = "South",
        #"Arunachal Pradesh"        = "North-East",
        #"Assam"                    = "North-East",
        #"Bihar"                    = "East",
        #"Chandigarh"               = "North",
        #"Chhattisgarh"             = "Central",
        #"DNH and DD"               = "West",
        #"Delhi"                    = "North",
        #"Goa"                      = "West",
        #"Gujarat"                  = "West",
        #"Haryana"                  = "North",
        #"Himachal Pradesh"         = "North",
        #"Jammu and Kashmir"        = "North",
        #"Jharkhand"                = "East",
        #"Karnataka"                = "South",
        #"Kerala"                   = "South",
        #"Ladakh"                   = "North",
        #"Madhya Pradesh"           = "Central",
        #"Maharashtra"              = "West",
        #"Manipur"                  = "North-East",
        #"Meghalaya"                = "North-East",
        #"Mizoram"                  = "North-East",
        #"Nagaland"                 = "North-East",
        #"Odisha"                   = "East",
        #"Puducherry"               = "South",
        #"Punjab"                   = "North",
        #"Rajasthan"                = "North",
        #"Sikkim"                   = "North-East",
        #"Tamil Nadu"               = "South",
        #"Tripura"                  = "North-East",
        #"Uttar Pradesh"            = "North",
        #"Uttarakhand"              = "North",
        #"West Bengal"              = "East"
    ],

    UTList = {
        "Andaman & Nicobar Island",
        "Chandigarh",
        "DNH and DD",
        "Delhi",
        "Jammu and Kashmir",
        "Ladakh",
        "Puducherry"
    },

    AddDisplayName = Table.AddColumn(
        AddKey,
        "State_Display_Name",
        each
            if [State_Raw] = "DNH and DD" then "Dadra & Nagar Haveli and Daman & Diu"
            else if [State_Raw] = "Andaman & Nicobar Island" then "Andaman & Nicobar Islands"
            else [State_Raw],
        type text
    ),

    AddMapName = Table.AddColumn(
        AddDisplayName,
        "State_Map_Name",
        each
            if [State_Raw] = "DNH and DD" then "Dadra and Nagar Haveli and Daman and Diu, India"
            else if [State_Raw] = "Andaman & Nicobar Island" then "Andaman and Nicobar Islands, India"
            else [State_Raw] & ", India",
        type text
    ),

    AddType = Table.AddColumn(
        AddMapName,
        "State_Or_UT",
        each if List.Contains(UTList, [State_Raw]) then "Union Territory" else "State",
        type text
    ),

    AddRegion = Table.AddColumn(
        AddType,
        "Region",
        each Record.FieldOrDefault(RegionMap, [State_Raw], "Unmapped"),
        type text
    ),

    Reordered = Table.ReorderColumns(
        AddRegion,
        {"State_Key", "State_Raw", "State_Display_Name", "State_Map_Name", "State_Or_UT", "Region"}
    )
in
    Reordered
