// Query Name: Dim_Date (Mark as Date Table on [Date])
// Daily calendar from 2014-01-01 to 2024-12-31 for full DAX Time Intelligence.
// Flags Is_Complete_Year = FALSE for 2024 (contains Jan 2024 only).
let
    StartDate     = #date(2014, 1, 1),
    EndDate       = #date(2024, 12, 31),
    MaxActualDate = #date(2024, 1, 31),
    DayCount      = Duration.Days(EndDate - StartDate) + 1,
    DateList      = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),
    BaseTable     = Table.FromList(DateList, Splitter.SplitByNothing(), {"Date"}, null, ExtraValues.Error),
    TypedDate     = Table.TransformColumnTypes(BaseTable, {{"Date", type date}}),

    AddYear       = Table.AddColumn(TypedDate, "Year", each Date.Year([Date]), Int64.Type),
    AddMonthNum   = Table.AddColumn(AddYear, "Month_Number", each Date.Month([Date]), Int64.Type),
    AddMonthShort = Table.AddColumn(AddMonthNum, "Month_Short", each Date.ToText([Date], "MMM", "en-US"), type text),
    AddMonthName  = Table.AddColumn(AddMonthShort, "Month_Name", each Date.ToText([Date], "MMMM", "en-US"), type text),
    AddQuarterNum = Table.AddColumn(AddMonthName, "Quarter_Number", each Date.QuarterOfYear([Date]), Int64.Type),
    AddQuarter    = Table.AddColumn(AddQuarterNum, "Quarter", each "Q" & Text.From([Quarter_Number]), type text),
    AddYearMonth  = Table.AddColumn(AddQuarter, "Year_Month", each Date.ToText([Date], "MMM yyyy", "en-US"), type text),
    AddYMSort     = Table.AddColumn(AddYearMonth, "Year_Month_Sort", each [Year] * 100 + [Month_Number], Int64.Type),
    AddCompleteYr = Table.AddColumn(AddYMSort, "Is_Complete_Year", each [Year] >= 2014 and [Year] <= 2023, type logical),
    AddPeriodType = Table.AddColumn(AddCompleteYr, "Year_Type", each if [Year] <= 2023 then "Complete Year" else "Partial Year (Jan Only)", type text),
    AddHasData    = Table.AddColumn(AddPeriodType, "Has_Actual_Data", each [Date] <= MaxActualDate, type logical),
    AddIsJan      = Table.AddColumn(AddHasData, "Is_January", each [Month_Number] = 1, type logical),
    AddFYStart    = Table.AddColumn(AddIsJan, "Fiscal_Year_Start", each if [Month_Number] >= 4 then [Year] else [Year] - 1, Int64.Type),
    AddFiscalFY   = Table.AddColumn(
        AddFYStart,
        "Fiscal_Year_IN",
        each "FY " & Text.From([Fiscal_Year_Start]) & "-" & Text.End(Text.From([Fiscal_Year_Start] + 1), 2),
        type text
    )
in
    AddFiscalFY
