#!/usr/bin/env Rscript
# Replay the ten documented saved-data examples with supplied R packages only.
argv <- commandArgs(trailingOnly = FALSE)
script <- sub("^--file=", "", argv[grepl("^--file=", argv)])
if(length(script) != 1L) stop("Run this file with Rscript.")
r_root <- dirname(normalizePath(script, mustWork = TRUE))
repo_root <- normalizePath(file.path(r_root, "../../.."), mustWork = TRUE)
args <- commandArgs(trailingOnly = TRUE)
if(length(args) != 2L || args[1] != "--output-root") {
  stop("Usage: Rscript ACS_Examples_Builder/examples/r/run_all.R --output-root NEW_FOLDER")
}
out <- path.expand(args[2])
if(dir.exists(out) && length(list.files(out, all.files = TRUE, no.. = TRUE))) {
  stop("Choose a new or empty output folder.")
}
dir.create(out, recursive = TRUE, showWarnings = FALSE)
out <- normalizePath(out, mustWork = TRUE)
index <- read.csv(file.path(r_root, "example_index.csv"), colClasses = "character", na.strings = "")
records <- list()
for(i in seq_len(nrow(index))) {
  job <- index[i, ]
  started <- format(Sys.time(), "%Y-%m-%dT%H:%M:%SZ", tz = "UTC")
  message("Running ", job$chart)
  result <- tryCatch({
    implementation <- new.env(parent = globalenv())
    source(file.path(repo_root, job$r), local = implementation)
    settings <- list(source = "csv", input_file = file.path(repo_root, job$input),
                     states = strsplit(job$states, ";", fixed = TRUE)[[1]],
                     output_dir = file.path(out, job$chart))
    if(!is.na(job$years)) settings$years <- as.integer(strsplit(job$years, ";", fixed = TRUE)[[1]])
    if(!is.na(job$mode)) settings$mode <- job$mode
    if(job$chart == "histogram") {
      settings$year <- 2024L
      settings$bin_width <- 10000
      do.call(implementation$run_histogram, settings)
    } else do.call(implementation$run, settings)
    list(status = "passed", error = "")
  }, error = function(e) list(status = "failed", error = conditionMessage(e)))
  records[[i]] <- data.frame(chart = job$chart, status = result$status,
    started_utc = started, output_directory = file.path(out, job$chart),
    error = result$error, stringsAsFactors = FALSE)
  write.csv(do.call(rbind, records), file.path(out, "execution_status.csv"), row.names = FALSE)
}
status <- do.call(rbind, records)
print(status[c("chart", "status", "error")], row.names = FALSE)
if(any(status$status != "passed")) quit(status = 1L)
message("All ten saved-data R jobs completed. Review outputs and parity evidence separately.")
