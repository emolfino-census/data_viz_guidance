#!/usr/bin/env Rscript
# Saved-data R counterpart; see ../README.md for the complete contract.
.source_files <- Filter(Negate(is.null), lapply(sys.frames(), function(e) e$ofile))
.script_file <- if(length(.source_files)) tail(.source_files,1)[[1]] else sub("^--file=", "", grep("^--file=",commandArgs(),value=TRUE)[1])
if(is.na(.script_file)) stop("Source this script by filename, or execute it with Rscript.")
.toolkit_impl <- new.env(parent=globalenv())
.toolkit_impl$toolkit_r_root <- normalizePath(file.path(dirname(.script_file),".."),mustWork=TRUE)
sys.source(file.path(.toolkit_impl$toolkit_r_root,"common","toolkit.R"),envir=.toolkit_impl)
run <- function(...) .toolkit_impl$run_example("population_pyramid",...)
if(sys.nframe()==0L) tryCatch(.toolkit_impl$toolkit_main("population_pyramid"),error=function(e){message(conditionMessage(e));quit(status=1L)})
