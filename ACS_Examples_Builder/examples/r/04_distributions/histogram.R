#!/usr/bin/env Rscript
# Saved-data R counterpart of examples/python/04_distributions/histogram.py.
# Base/recommended R only. CSV and data.frame inputs make no network requests.

pad_identifier <- function(x, width) {
  vapply(as.character(x), function(s) {
    if (is.na(s)) return(NA_character_)
    paste0(strrep("0", max(0L, width - nchar(s))), s)
  }, character(1), USE.NAMES = FALSE)
}

load_counties <- function(source = "csv", states, year = 2024L,
                          input_file = NULL, dataframe = NULL, max_states = 6L) {
  source <- tolower(trimws(source))
  if (!source %in% c("csv", "dataframe")) {
    stop("R supports csv or dataframe; use the documented Python acquisition route for API/Excel inputs.")
  }
  states <- unique(states)
  if (!length(states) || length(states) > max_states) stop(paste("Specify 1 to", max_states, "states."))
  if (length(year) != 1L || !is.finite(year) || year != trunc(year) ||
      year < 2010 || year > 2024) stop("Example mappings cover integer release years 2010 through 2024.")
  if (source == "csv") {
    if (is.null(input_file) || !file.exists(path.expand(input_file))) stop("CSV mode requires an existing input_file.")
    # Keep FIPS/GEOID zero padding and all source columns. Numeric analytical
    # columns are normalized below; the exported CSV retains the source schema.
    df <- read.csv(path.expand(input_file), colClasses = "character",
                   check.names = FALSE, stringsAsFactors = FALSE,
                   na.strings = c("", "NA", "N/A", "NaN", "nan", "NULL", "null",
                                  "None", "<NA>", "#N/A", "#NA", "-NaN", "-nan"))
  } else {
    if (!is.data.frame(dataframe)) stop("source=dataframe requires a data.frame.")
    df <- dataframe
  }
  number <- function(x) suppressWarnings(as.numeric(as.character(x)))
  if (!"year" %in% names(df)) stop("Missing required year column.")
  years <- number(df$year)
  if (anyNA(years) || any(years != year)) stop("All input rows must match the requested release year.")
  acs <- c("NAME", "state", "county", "B19013_001E", "B19013_001M", "state_name")
  tidy <- c("NAME", "state_name", "GEOID", "median_income", "moe_90")
  if (!all(acs %in% names(df)) && !all(tidy %in% names(df))) {
    stop("Expected ACS columns with state_name, or NAME, state_name, GEOID, median_income, moe_90, year.")
  }
  selected <- df[df$state_name %in% states, , drop = FALSE]
  if (all(acs %in% names(df))) {
    selected$GEOID <- paste0(pad_identifier(selected$state, 2L),
                             pad_identifier(selected$county, 3L))
    selected$median_income <- number(selected$B19013_001E)
    selected$moe_90 <- number(selected$B19013_001M)
  } else {
    selected$GEOID <- pad_identifier(selected$GEOID, 5L)
    selected$median_income <- number(selected$median_income)
    selected$moe_90 <- number(selected$moe_90)
  }
  if (!all(states %in% selected$state_name)) stop("Missing requested states.")
  if (anyDuplicated(selected[c("state_name", "GEOID")])) stop("Duplicate county GEOID within state.")
  if (anyNA(selected$GEOID) || !all(grepl("^[0-9]{5}$", selected$GEOID))) {
    stop("GEOID must be a five-digit county geographic identifier.")
  }
  if (anyNA(selected$NAME)) stop("NAME is required for each county.")
  selected$valid_income <- is.finite(selected$median_income) & selected$median_income > 0
  selected$valid_moe <- is.finite(selected$moe_90) & selected$moe_90 >= 0
  rownames(selected) <- NULL
  selected
}

count_bins <- function(values, edges) {
  # Exact [lower, upper) membership; the final upper endpoint is included.
  # Do not use hist() defaults: their right-closure and boundary fuzz differ
  # from numpy.histogram. Draw from these computed counts instead.
  indices <- findInterval(values, edges, rightmost.closed = TRUE)
  if (anyNA(indices) || any(indices < 1L | indices >= length(edges))) {
    stop("Every valid observation must belong to exactly one bin.")
  }
  tabulate(indices, nbins = length(edges) - 1L)
}

build_histogram_bins <- function(df, states, bin_width) {
  if (length(bin_width) != 1L || !is.numeric(bin_width) ||
      !is.finite(bin_width) || bin_width <= 0) stop("bin_width must be a positive finite amount in dollars.")
  valid <- df[df$valid_income, , drop = FALSE]
  for (state in states) {
    if (sum(valid$state_name == state) < 5L) stop(paste(state, "needs at least five valid county estimates."))
  }
  low <- floor(min(valid$median_income) / bin_width) * bin_width
  high <- ceiling(max(valid$median_income) / bin_width) * bin_width
  if (high <= low) high <- low + bin_width
  # Match the Python generator's np.arange(low, high + width*1.01, width),
  # including its extra upper interval. Preserve zero-count bins.
  n_edges <- ceiling((high + bin_width * 1.01 - low) / bin_width)
  if (!is.finite(n_edges) || n_edges > 150 || n_edges < 2) stop("Invalid bin count; choose a different width.")
  step <- (low + bin_width) - low
  edges <- low + seq.int(0L, as.integer(n_edges) - 1L) * step
  if (any(diff(edges) <= 0)) stop("Bin width is too small for this numeric domain.")
  bins <- lapply(states, function(state) {
    values <- valid$median_income[valid$state_name == state]
    counts <- count_bins(values, edges)
    if (sum(counts) != length(values)) stop("Bin counts must reconcile to valid county observations.")
    data.frame(state = state, bin_lower_inclusive = head(edges, -1L),
               bin_upper_exclusive_except_last = tail(edges, -1L),
               county_count = counts, stringsAsFactors = FALSE)
  })
  list(valid = valid, edges = edges, bins = do.call(rbind, bins))
}

html_escape <- function(x) {
  x <- as.character(x)
  for (pair in list(c("&", "&amp;"), c("<", "&lt;"), c(">", "&gt;"),
                    c('"', "&quot;"), c("'", "&#39;"))) {
    x <- gsub(pair[1], pair[2], x, fixed = TRUE)
  }
  x
}

data_table <- function(caption, df) {
  headers <- paste0('<th scope="col">', html_escape(names(df)), '</th>', collapse = "")
  rows <- vapply(seq_len(nrow(df)), function(i) {
    values <- vapply(df, function(col) {
      value <- col[i]
      if (is.na(value)) "NaN" else if (is.logical(value)) {
        if (value) "True" else "False"
      } else as.character(value)
    }, character(1))
    cells <- paste0('<td>', html_escape(values), '</td>')
    # State, bin-state or county name is the row identifier.
    cells[1] <- paste0('<th scope="row">', html_escape(values[1]), '</th>')
    paste0('<tr>', paste0(cells, collapse = ""), '</tr>')
  }, character(1))
  paste0('<table><caption>', html_escape(caption), '</caption><thead><tr>',
         headers, '</tr></thead><tbody>', paste0(rows, collapse = "\n"), '</tbody></table>')
}

json_quote <- function(s) {
  chars <- vapply(utf8ToInt(enc2utf8(s)), function(code) {
    if (code == 34) '\\"' else if (code == 92) '\\\\' else if (code < 32) {
      sprintf("\\u%04x", code)
    } else intToUtf8(code)
  }, character(1))
  paste0('"', paste0(chars, collapse = ""), '"')
}

json_value <- function(x) {
  if (is.null(x)) return("null")
  if (is.list(x)) {
    if (!is.null(names(x))) return(paste0("{", paste(vapply(seq_along(x), function(i) {
      paste0(json_quote(names(x)[i]), ": ", json_value(x[[i]]))
    }, character(1)), collapse = ",\n"), "}"))
    return(paste0("[", paste(vapply(x, json_value, character(1)), collapse = ", "), "]"))
  }
  if (length(x) != 1L) return(json_value(as.list(x)))
  if (is.na(x)) return("null")
  if (is.logical(x)) return(if (x) "true" else "false")
  if (is.numeric(x)) return(if (is.finite(x)) format(x, scientific = FALSE, trim = TRUE, digits = 17) else "null")
  json_quote(as.character(x))
}

make_figure <- function(valid, bins, states, year, edges, output_file, format) {
  if (format == "png") {
    png(output_file, width = 10, height = 3 * length(states), units = "in", res = 180)
  } else {
    svg(output_file, width = 10, height = 3 * length(states))
  }
  on.exit(dev.off(), add = TRUE)
  par(mfrow = c(length(states), 1L), mar = c(3.1, 4.8, 2.1, 2.4),
      oma = c(2.0, 0, 3.2, 0), las = 1, family = "sans", cex = 0.95)
  for (i in seq_along(states)) {
    state <- states[i]
    counts <- bins$county_count[bins$state == state]
    top <- max(counts) * 1.12
    plot(NA, xlim = range(edges), ylim = c(0, top), xaxs = "i", yaxs = "i",
         xlab = "", ylab = "", axes = FALSE)
    ticks <- pretty(c(0, max(counts)))
    ticks <- ticks[ticks >= 0 & ticks <= top & ticks == trunc(ticks)]
    abline(h = ticks, col = "#E4E7E8", lwd = 0.7)
    rect(head(edges, -1L), 0, tail(edges, -1L), counts,
         col = "#BDD7E7", border = "#153D58", lwd = 0.9)
    axis(2, at = ticks)
    if (i == length(states)) {
      xticks <- pretty(range(edges))
      xticks <- xticks[xticks >= min(edges) & xticks <= max(edges)]
      axis(1, at = xticks, labels = format(xticks, big.mark = ",", scientific = FALSE, trim = TRUE))
    }
    box()
    title(main = sprintf("%s (n=%d counties/equivalents)", state,
                         sum(valid$state_name == state)), adj = 0, cex.main = 1.0)
    mtext("Number of counties", side = 2, line = 3.4, las = 0, cex = 0.85)
  }
  mtext("Distribution of county income estimates (not household incomes)", outer = TRUE,
        side = 3, line = 1.4, cex = 1.05)
  mtext(sprintf("County median household-income estimate (%d inflation-adjusted USD)", year),
        outer = TRUE, side = 1, line = 0, cex = 0.85)
  mtext(sprintf("Source: %d–%d ACS 5-Year B19013. Count scales vary; source MOEs are in the data table.", year - 4L, year),
        outer = TRUE, side = 1, line = 1.1, cex = 0.65)
}

run_histogram <- function(source = "csv", states = c("Florida", "Georgia", "Virginia"),
                          year = 2024L, input_file = NULL, dataframe = NULL,
                          output_dir = "./histogram_outputs", bin_width = 10000) {
  states <- unique(states)
  df <- load_counties(source, states, year, input_file, dataframe)
  result <- build_histogram_bins(df, states, bin_width)
  valid <- result$valid
  bins <- result$bins
  summary <- do.call(rbind, lapply(states, function(state) {
    data.frame(state = state, total_counties = sum(df$state_name == state),
               valid_counties = sum(valid$state_name == state),
               excluded_counties = sum(df$state_name == state & !df$valid_income))
  }))
  out <- path.expand(output_dir)
  dir.create(out, recursive = TRUE, showWarnings = FALSE)
  if (!dir.exists(out)) stop("Could not create output directory.")
  old_options <- options(scipen = 999)
  on.exit(options(old_options), add = TRUE)
  write.csv(df, file.path(out, "histogram_county_data.csv"), row.names = FALSE, na = "")
  write.csv(bins, file.path(out, "histogram_bins.csv"), row.names = FALSE, na = "")
  write.csv(summary, file.path(out, "histogram_summary.csv"), row.names = FALSE, na = "")
  for (format in c("png", "svg")) {
    make_figure(valid, bins, states, year, result$edges,
                file.path(out, paste0("histogram_acs.", format)), format)
  }
  description <- paste0("Histograms show counts of counties across ",
    format(round(bin_width), big.mark = ",", scientific = FALSE, trim = TRUE),
    "-dollar-wide bins of county median household-income estimates from ",
    year, " ACS 5-year for ", paste(states, collapse = ", "),
    ". These are county estimates, not household-level incomes. Shared bin boundaries allow comparisons. ",
    "Published 90% margins of error are available in the county data table.")
  writeLines(description, file.path(out, "histogram_alt_text_draft.txt"), useBytes = TRUE)
  html <- paste0('<!doctype html><html lang="en"><head><meta charset="utf-8">',
    '<title>County income histogram data</title></head><body><h1>County income histogram data</h1><p>',
    html_escape(description), '</p><p>Intervals include the lower boundary and exclude the upper boundary, ',
    'except the final interval includes its upper endpoint. The ACS reference period is ',
    year - 4L, '–', year, '. Published county MOEs do not describe the histogram’s sampling-error distribution.</p>',
    data_table("County summary", summary), data_table("Histogram bins", bins),
    data_table("County records and published 90% MOEs", df[c("NAME", "state_name", "GEOID",
      "median_income", "moe_90", "valid_income", "valid_moe")]), '</body></html>')
  writeLines(html, file.path(out, "histogram_data_table.html"), useBytes = TRUE)
  manifest <- list(visualization = "histogram", input_mode = source,
    input_file = if (source == "csv") input_file else NULL,
    source_metadata = "Analyst-provided local dataset; provenance must be verified",
    dataset_year = year, states = as.list(states), observation_unit = "county",
    metric = "county median household income estimate (not individual household income)",
    county_rows = nrow(df), valid_county_rows = nrow(valid), excluded_count = nrow(df) - nrow(valid),
    r = R.version.string, timestamp_utc = format(Sys.time(), "%Y-%m-%dT%H:%M:%SZ", tz = "UTC"),
    api_key_saved = FALSE, manual_section_508_verification = "not performed",
    bin_width_usd = bin_width, bin_count_reconciled = TRUE, common_bins_all_states = TRUE,
    last_bin_right_endpoint_included = TRUE)
  writeLines(json_value(manifest), file.path(out, "histogram_manifest.json"), useBytes = TRUE)
  invisible(manifest)
}

main <- function(args = commandArgs(trailingOnly = TRUE)) {
  if (any(args %in% c("--help", "-h"))) {
    cat("Usage: Rscript histogram.R --source csv --input-file counties.csv [--states Florida Georgia Virginia]\n",
        "  [--year 2024] [--bin-width 10000] [--output-dir ./histogram_outputs]\n",
        "CSV input requires the Python county schema and release year. No network/API key.\n", sep = "")
    return(invisible(NULL))
  }
  config <- list(source = "csv", states = c("Florida", "Georgia", "Virginia"), year = 2024L,
                 input_file = NULL, bin_width = 10000, output_dir = "./histogram_outputs")
  fields <- c("--source" = "source", "--input-file" = "input_file", "--year" = "year",
              "--bin-width" = "bin_width", "--output-dir" = "output_dir")
  i <- 1L
  while (i <= length(args)) {
    key <- args[i]
    if (key == "--states") {
      j <- i + 1L
      while (j <= length(args) && !startsWith(args[j], "--")) j <- j + 1L
      if (j == i + 1L) stop("--states requires at least one state.")
      config$states <- args[seq.int(i + 1L, j - 1L)]
      i <- j
    } else {
      if (!key %in% names(fields)) stop(paste("Unknown argument:", key))
      if (i == length(args)) stop(paste("Missing value for", key))
      config[[fields[[key]]]] <- args[i + 1L]
      i <- i + 2L
    }
  }
  config$year <- suppressWarnings(as.numeric(config$year))
  config$bin_width <- suppressWarnings(as.numeric(config$bin_width))
  result <- do.call(run_histogram, config)
  cat("Saved", result$valid_county_rows, "valid county estimates to", config$output_dir, "\n")
}

if (sys.nframe() == 0L) {
  tryCatch(main(), error = function(e) { message(conditionMessage(e)); quit(status = 1L) })
}
