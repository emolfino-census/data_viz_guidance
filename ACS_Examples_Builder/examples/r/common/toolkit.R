# Executable, saved-data R counterparts of the nine remaining Python examples.
# No Python subprocess, Census API call, or external R package is used here.

histogram_helpers <- new.env()
sys.source(file.path(toolkit_r_root, "04_distributions", "histogram.R"), envir = histogram_helpers)
json_value <- histogram_helpers$json_value
html_escape <- histogram_helpers$html_escape
arr <- function(x) unname(as.list(x))
num <- function(x) suppressWarnings(as.numeric(as.character(x)))
states_fips <- setNames(c("01","02","04","05","06","08","09","10","11","12","13","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36","37","38","39","40","41","42","44","45","46","47","48","49","50","51","53","54","55","56"),
 c("Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","District of Columbia","Florida","Georgia","Hawaii","Idaho","Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia","Washington","West Virginia","Wisconsin","Wyoming"))
relationship_vars <- c("NAME","B19013_001E","B19013_001M","B17001_001E","B17001_002E","B17001_002M","B01003_001E")
nested_b <- sprintf("B03002_%03dE", c(1:9,12))
nested_d <- sprintf("DP03_%04dE",95:99)
age_labels <- c("0–4","5–9","10–14","15–19","20–24","25–29","30–34","35–39","40–44","45–49","50–54","55–59","60–64","65–69","70–74","75–79","80–84","85+")
age_indices <- list(3,4,5,c(6,7),c(8,9,10),11,12,13,14,15,16,17,c(18,19),c(20,21),22,23,24,25)

need <- function(df, columns) {
  missing <- setdiff(columns,names(df))
  if(length(missing)) stop(paste("Missing required columns:",paste(missing,collapse=", ")))
}
numeric_columns <- function(df, columns, integer = FALSE) {
  need(df,columns)
  for (name in columns) {
    df[[name]] <- num(df[[name]])
    if(anyNA(df[[name]]) || any(!is.finite(df[[name]])) || any(df[[name]] < 0)) stop(paste(name,"contains missing, suppressed or invalid data."))
    if(integer && any(df[[name]] != trunc(df[[name]]))) stop(paste(name,"must contain integer counts."))
  }
  df
}
load_saved <- function(source,input_file,dataframe) {
  if(!source %in% c("csv","dataframe")) stop("R implements csv and dataframe input; use the Python acquisition route for API/Excel.")
  if(source == "dataframe") {
    if(!is.data.frame(dataframe)) stop("dataframe input must be an R data.frame.")
    return(dataframe)
  }
  if(is.null(input_file) || !file.exists(path.expand(input_file))) stop("CSV input requires an existing file.")
  read.csv(path.expand(input_file),colClasses="character",check.names=FALSE,stringsAsFactors=FALSE,
           na.strings=c("","NA","N/A","NaN","nan","NULL","null","None","<NA>","#N/A","#NA","-NaN","-nan"))
}
source_metadata <- function(source,input_file) {
  list(input_mode=source,local_input=if(source=="csv") normalizePath(path.expand(input_file),mustWork=TRUE) else NULL,
       credentials_saved=FALSE,source_provenance="Analyst-provided; verify metadata for local inputs")
}
write_json <- function(value,path) writeLines(json_value(value),path,useBytes=TRUE)
write_data <- function(df,path) write.csv(df,path,row.names=FALSE,na="")
html_table <- function(caption,df) {
  header <- paste0('<th scope="col">',html_escape(names(df)),'</th>',collapse="")
  rows <- vapply(seq_len(nrow(df)),function(i) {
    cells <- vapply(df,function(col) {
      value <- col[i]
      if(is.na(value)) "NaN" else if(is.logical(value)) if(value) "True" else "False"
      else if(is.numeric(value)) sprintf("%.17g",value) else as.character(value)
    },character(1))
    tags <- paste0('<td>',html_escape(cells),'</td>')
    tags[1] <- paste0('<th scope="row">',html_escape(cells[1]),'</th>')
    paste0('<tr>',paste0(tags,collapse=""),'</tr>')
  },character(1))
  paste0('<table><caption>',html_escape(caption),'</caption><thead><tr>',header,
         '</tr></thead><tbody>',paste(rows,collapse="\n"),'</tbody></table>')
}
write_html <- function(path,title,description,tables) {
  body <- paste0(vapply(names(tables),function(n) html_table(n,tables[[n]]),character(1)),collapse="\n")
  writeLines(paste0('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>',
    html_escape(title),'</title></head><body><main><h1>',html_escape(title),'</h1><p>',html_escape(description),'</p>',body,'</main></body></html>'),path,useBytes=TRUE)
}
figure_pair <- function(out,stem,draw,width=10,height=6) {
  for(format in c("png","svg")) {
    path <- file.path(out,paste0(stem,".",format))
    if(format=="png") png(path,width=width,height=height,units="in",res=150) else svg(path,width=width,height=height)
    tryCatch(draw(),finally=dev.off())
  }
}
component_outputs <- function(df,out,stem,title,description,metadata) {
  write_data(df,file.path(out,paste0(stem,".csv")))
  write_html(file.path(out,paste0(stem,".html")),title,description,list("Source values and derived measures"=df))
  writeLines(description,file.path(out,paste0(stem,"_alt_text_draft.txt")),useBytes=TRUE)
  write_json(c(metadata,list(note="Manual Section 508/WCAG testing required; statistical results require source review.",r=R.version.string)),file.path(out,paste0(stem,"_manifest.json")))
}
select_components <- function(df,states,year) {
  if(year != 2024) stop("Component examples are documented for 2024 ACS 1-Year.")
  need(df,"NAME")
  if(!is.null(states)) {
    wanted <- unique(tolower(trimws(states)))
    df <- df[tolower(trimws(df$NAME)) %in% wanted,,drop=FALSE]
    if(!setequal(wanted,tolower(df$NAME))) stop("Requested geography not found.")
  }
  if("year" %in% names(df)) {
    yy <- num(df$year)
    if(anyNA(yy) || any(!is.finite(yy))) stop("Invalid year.")
    df$year <- trunc(yy)
    df <- df[df$year==year,,drop=FALSE]
  }
  if(!nrow(df)) stop("No records after geography/year selection.")
  if(anyDuplicated(df$NAME)) stop("Expected unique geography records.")
  df
}

bubble_marker_areas <- function(population) population/max(population)*1700
run_relationship <- function(chart,df,states,out,source,input_file) {
  aliases <- c(state="NAME",median_household_income_usd="B19013_001E",income_moe_90_usd="B19013_001M",poverty_universe="B17001_001E",below_poverty_count="B17001_002E",below_poverty_count_moe_90="B17001_002M",total_population="B01003_001E")
  if(all(names(aliases) %in% names(df))) names(df)[match(names(aliases),names(df))] <- aliases
  need(df,relationship_vars)
  if("year" %in% names(df) && (anyNA(num(df$year)) || any(num(df$year)!=2024))) stop("Relationship examples require year 2024.")
  if(anyNA(df$NAME) || any(trimws(df$NAME)=="")) stop("Missing geography name.")
  if(is.null(states)) states <- sort(unique(as.character(df$NAME)))
  if(!length(states) || anyDuplicated(states)) stop("Choose unique states.")
  d <- df[df$NAME %in% states,,drop=FALSE]
  if(nrow(d)!=length(states) || anyDuplicated(d$NAME)) stop("Missing or duplicate states.")
  d <- numeric_columns(d,relationship_vars[-1])
  if(any(d$B17001_001E<=0) || any(d$B01003_001E<=0) || any(d$B17001_002E>d$B17001_001E)) stop("Invalid poverty denominator, numerator or population.")
  d <- d[order(d$NAME),,drop=FALSE]
  result <- data.frame(state=d$NAME,median_household_income_usd=d$B19013_001E,income_moe_90_usd=d$B19013_001M,
    poverty_universe=d$B17001_001E,below_poverty_count=d$B17001_002E,below_poverty_count_moe_90=d$B17001_002M,total_population=d$B01003_001E,
    poverty_percent=100*d$B17001_002E/d$B17001_001E,year=2024,source_dataset="2024 ACS 1-year Detailed Tables",stringsAsFactors=FALSE)
  is_bubble <- chart=="bubble_chart"
  description <- paste(if(is_bubble) "Bubble chart" else "Scatter plot","of 2024 ACS state income and poverty. The poverty percentage is 100 times the below-poverty count divided by its poverty-status universe.",
    if(is_bubble) "Bubble area is proportional to total population." else "Every point has the same marker area; population is not encoded.",
    "State labels identify observations; the table retains published income and count MOEs. No MOE for the derived ratio, causal conclusion, or significance test is asserted.")
  write_data(result,file.path(out,paste0(chart,"_data.csv")))
  cols <- c("state","median_household_income_usd","income_moe_90_usd","poverty_percent","below_poverty_count","below_poverty_count_moe_90","poverty_universe","total_population")
  write_html(file.path(out,paste0(chart,"_table.html")),"2024 ACS state income and poverty",description,list("State source values"=result[cols]))
  writeLines(description,file.path(out,paste0(chart,"_alt_text_draft.txt")),useBytes=TRUE)
  figure_pair(out,chart,function(){
    if(is_bubble) layout(matrix(c(1,2),nrow=1),widths=c(4.5,1.8))
    par(mar=c(5.5,5.0,3.5,1.0),oma=c(1.5,0,0,0),las=1)
    draw <- if(is_bubble) result[order(-result$total_population),] else result
    area <- if(is_bubble) bubble_marker_areas(draw$total_population) else rep(90,nrow(draw))
    plot(draw$median_household_income_usd,draw$poverty_percent,pch=21,cex=sqrt(area)/10,
      bg="#BDD7E7",col="#153D58",xlab="Median household income (2024 dollars)",ylab="Below poverty (% of poverty-status universe)",
      xlim=c(max(0,min(draw$median_household_income_usd)*.82),max(draw$median_household_income_usd)*1.14),
      ylim=c(0,max(1,max(draw$poverty_percent)*1.28)),main=if(is_bubble) "Income, poverty and population" else "Income and poverty")
    # Separate nearby labels in display coordinates and connect them to the
    # observations. The points retain their original analytical coordinates.
    label_y <- draw$poverty_percent + .55
    label_order <- order(label_y)
    if(length(label_order)>1L) for(j in 2:length(label_order)) {
      i <- label_order[j]; previous <- label_order[j-1L]
      label_y[i] <- max(label_y[i],label_y[previous]+.8)
    }
    segments(draw$median_household_income_usd,draw$poverty_percent+.15,
             draw$median_household_income_usd,label_y-.18,col="#5B5B5B")
    text(draw$median_household_income_usd,label_y,labels=draw$state,cex=.72,xpd=NA)
    if(is_bubble) {
      par(mar=c(5.5,0,3.5,1));plot.new();plot.window(c(0,1),c(0,1));title(main="Population area key",cex.main=.85)
      key <- c(5000000,15000000,30000000)
      points(rep(.38,3),c(.78,.5,.22),pch=21,bg="#BDD7E7",col="#153D58",cex=sqrt(key/max(draw$total_population)*1700)/10)
      text(.38,c(.68,.39,.1),paste(key/1e6,"million"),cex=.8)
    }
    mtext("2024 ACS 1-Year B19013, B17001, B01003. Published MOEs are in the table; no significance test.",side=1,outer=TRUE,line=.2,cex=.6)
  },width=11,height=6.5)
  checks <- list(required_state_rows=TRUE,one_row_per_state=TRUE,nonnegative_population=TRUE,valid_poverty_fraction=TRUE)
  checks[[if(is_bubble) "population_proportional_bubble_area" else "uniform_point_size"]] <- TRUE
  checks$moe_for_derived_ratio_claimed <- FALSE
  manifest <- list(source="analyst-provided dataset (metadata must be verified)",year=2024,variables=arr(relationship_vars),states=arr(states),
    point_estimate_definition="100 * B17001_002E / B17001_001E",
    size_encoding=if(is_bubble) "bubble marker area in points squared proportional to B01003_001E" else "constant marker size; no third variable encoded",
    moe_note="No derived poverty percentage MOE computed; published count and income MOEs retained.",r=R.version.string,checks=checks,
    manual_accessibility_verification="NOT PERFORMED",live_census_api_execution="not requested (local input)",input_mode=source,
    source_file=if(is.null(input_file)) NULL else basename(input_file),api_used=FALSE,user_provided_data=TRUE,input_schema="Census raw or normalized")
  write_json(manifest,file.path(out,paste0(chart,"_manifest.json")))
  result
}

run_boxplot <- function(source,input_file,dataframe,states,year,out) {
  if(is.null(states)) states <- c("Florida","Georgia","Texas","Virginia")
  states <- unique(states)
  d <- histogram_helpers$load_counties(source,states,year,input_file,dataframe,max_states=12L)
  summaries <- lapply(states,function(s){
    v <- d$median_income[d$state_name==s & d$valid_income]
    if(length(v)<4) stop("Boxplot requires at least four valid counties per state.")
    q <- quantile(v,c(.25,.5,.75),type=7,names=FALSE);iqr <- q[3]-q[1]
    lo <- min(v[v>=q[1]-1.5*iqr]);hi <- max(v[v<=q[3]+1.5*iqr])
    data.frame(state=s,valid_counties=length(v),q1=q[1],median=q[2],q3=q[3],whisker_low=lo,whisker_high=hi,outlier_count=sum(v<lo|v>hi))
  })
  summary <- do.call(rbind,summaries)
  write_data(d,file.path(out,"boxplot_county_data.csv"));write_data(summary,file.path(out,"boxplot_summary.csv"))
  desc <- paste("County median household-income estimates,",year-4,"to",year,"ACS 5-Year.",
    "Boxes show type-7 25th and 75th percentiles; central lines show medians. Whiskers end at observed values within 1.5 IQR; circles show outlier counties. One county is one observation, not one household. Quartiles are not uncertainty intervals; source MOEs are retained in the table.")
  writeLines(desc,file.path(out,"boxplot_alt_text_draft.txt"),useBytes=TRUE)
  write_html(file.path(out,"boxplot_data_table.html"),"County income boxplot data",desc,
    list("Distribution summaries"=summary,"County records and published MOEs"=d[c("NAME","state_name","GEOID","median_income","moe_90","valid_income","valid_moe")]))
  figure_pair(out,"boxplot_acs",function(){
    par(mar=c(5,6,3,2),oma=c(1.8,0,0,0),las=1)
    fliers <- lapply(seq_along(states),function(i){v<-d$median_income[d$state_name==states[i]&d$valid_income];v[v<summary$whisker_low[i]|v>summary$whisker_high[i]]})
    bxp(list(stats=t(as.matrix(summary[c("whisker_low","q1","median","q3","whisker_high")])),n=summary$valid_counties,
      conf=matrix(0,nrow=2,ncol=length(states)),out=unlist(fliers),group=rep(seq_along(states),lengths(fliers)),names=states),
      horizontal=TRUE,boxfill="#BDD7E7",border="#153D58",medcol="#80350C",main="Distributions of county income estimates",xlab=paste("County median household income (",year," dollars)",sep=""))
    mtext("County estimates, not household incomes. Whiskers: 1.5 IQR; circles: outlier counties.",side=1,outer=TRUE,cex=.65)
  },height=max(5.7,.55*length(states)+2.5))
  write_json(list(visualization="boxplot",input_mode=source,input_file=if(source=="csv") input_file else NULL,
    source_metadata="Analyst-provided local dataset; provenance must be verified",dataset_year=year,states=arr(states),observation_unit="county",
    metric="county median household income estimate (not individual household income)",county_rows=nrow(d),valid_county_rows=sum(d$valid_income),excluded_count=sum(!d$valid_income),
    r=R.version.string,timestamp_utc=format(Sys.time(),"%Y-%m-%dT%H:%M:%SZ",tz="UTC"),api_key_saved=FALSE,manual_section_508_verification="not performed",
    whisker_rule="1.5*IQR; outliers shown",published_MOE_use="retained for individual county estimates; boxplot quartiles are not uncertainty limits"),file.path(out,"boxplot_manifest.json"))
  summary
}

run_uncertainty <- function(d,out,source,year) {
  vars <- c("B19013_001E","B19013_001M");d<-numeric_columns(d,vars)
  if(any(d$B19013_001E<=0)) stop("Income estimates must be strictly positive.")
  d<-d[order(d$NAME),,drop=FALSE];d$ci_lower_90<-d$B19013_001E-d$B19013_001M;d$ci_upper_90<-d$B19013_001E+d$B19013_001M
  result<-d[c("NAME",vars,"ci_lower_90","ci_upper_90")]
  desc<-"2024 ACS 1-Year B19013 county-independent state estimates with published 90% MOEs. Dots show estimates; each interval is estimate minus/plus MOE. A negative lower endpoint is retained, not silently clipped. Intervals alone do not establish significance."
  figure_pair(out,"uncertainty_acs",function(){
    par(mar=c(5,7,3,2),las=1);y<-seq_len(nrow(d));plot(d$B19013_001E,y,xlim=range(d$ci_lower_90,d$ci_upper_90),ylim=c(.5,nrow(d)+.5),yaxt="n",pch=19,col="#174C67",xlab="Median household income (2024 dollars)",ylab="",main="Income estimates and published 90% MOEs")
    axis(2,at=y,labels=d$NAME);arrows(d$ci_lower_90,y,d$ci_upper_90,y,angle=90,code=3,length=.06,col="#333333");points(d$B19013_001E,y,pch=19,col="#174C67")
  },height=max(4,.47*nrow(d)+2))
  component_outputs(result,out,"uncertainty_acs","ACS income estimates and intervals",desc,list(source_mode=source,year=year,states=arr(d$NAME),variables=arr(vars),confidence_level="90%",api_key_saved=FALSE))
  result
}

run_pyramid <- function(d,out,source,year,mode) {
  if(!mode %in% c("percent","count")) stop("mode must be percent or count.")
  d<-numeric_columns(d,sprintf("B01001_%03dE",1:49))
  records<-list();checks<-list()
  for(i in seq_len(nrow(d))) {
    row<-d[i,,drop=FALSE];total<-row$B01001_001E;male<-row$B01001_002E;female<-row$B01001_026E
    if(total<=0 || male+female!=total) stop("Male plus female must equal positive total.")
    sums<-c(Male=0,Female=0)
    for(j in seq_along(age_indices)) for(sex in c("Male","Female")) {
      offset<-if(sex=="Male") 0 else 24
      count<-trunc(sum(unlist(row[sprintf("B01001_%03dE",age_indices[[j]]+offset)],use.names=FALSE)))
      sums[sex]<-sums[sex]+count
      records[[length(records)+1L]]<-data.frame(NAME=row$NAME,year=year,age_group=age_labels[j],sex=sex,count=count,percent_of_total=100*count/total,denominator=total)
    }
    if(sums[["Male"]]!=male || sums[["Female"]]!=female) stop("Age bins must reconcile to sex totals.")
    checks[[length(checks)+1L]]<-list(NAME=as.character(row$NAME),total=total,male=male,female=female,age_bins_reconciled=TRUE)
  }
  result<-do.call(rbind,records);geos<-unique(result$NAME);col<-if(mode=="percent") "percent_of_total" else "count";mx<-max(result[[col]])*1.15
  figure_pair(out,"population_pyramid_acs",function(){
    par(mfrow=c(length(geos),1),mar=c(4.2,5.5,3.1,2),las=1)
    for(s in geos) {
      sub<-result[result$NAME==s,];m<-sub[sub$sex=="Male",col];f<-sub[sub$sex=="Female",col];y<-seq_along(age_labels)
      plot(NA,xlim=c(-mx,mx),ylim=c(.3,length(y)+.8),axes=FALSE,xlab=if(mode=="percent") "Percent of entire state population" else "Population count",ylab="",main=paste(s,"— 2024 ACS population by age and sex"))
      rect(-m,y-.35,0,y+.35,col="#174C67",border=NA);rect(0,y-.35,f,y+.35,col="#DCA34A",border="#8B4F18")
      rect(0,y-.35,f,y+.35,density=18,angle=45,col="#8B4F18")
      axis(2,at=y,labels=age_labels,cex.axis=.75);ticks<-pretty(c(-mx,mx));axis(1,at=ticks,labels=if(mode=="percent") paste0(abs(ticks),"%") else format(abs(ticks),big.mark=",",scientific=FALSE,trim=TRUE));abline(v=0)
      legend("topleft",c("Male (left)","Female (right, hatched)"),fill=c("#174C67","#DCA34A"),bty="n",cex=.7)
    }
  },height=5*length(geos))
  desc<-"2024 ACS 1-Year B01001 mirrored population pyramids: male left, female right; 18 common age groups ending in 85+. Both sexes share one scale. Percentages use the entire state population, so male and female cells together sum to 100% per geography. Source counts and denominators are in the table."
  component_outputs(result,out,"population_pyramid_acs","ACS age-sex population table",desc,list(source_mode=source,year=year,geographies=arr(geos),mode=mode,validation=checks,api_key_saved=FALSE))
  result
}

run_nested <- function(d,out,source,year) {
  d<-numeric_columns(d,c(nested_b,nested_d))
  if(any(d$B03002_001E<=0) || any(d$DP03_0095E<=0)) stop("Denominators must be positive.")
  if(any(d$B03002_002E+d$B03002_012E!=d$B03002_001E)) stop("Origin groups must sum to total.")
  if(any(rowSums(d[sprintf("B03002_%03dE",3:9)])!=d$B03002_002E)) stop("Nested non-Hispanic race counts must reconcile.")
  if(any(d$DP03_0096E+d$DP03_0099E!=d$DP03_0095E)) stop("Insured plus uninsured must equal universe.")
  if(any(d$DP03_0097E>d$DP03_0096E) || any(d$DP03_0098E>d$DP03_0096E)) stop("Coverage types must be contained in insured.")
  d$not_hispanic_pct<-100*d$B03002_002E/d$B03002_001E;d$hispanic_pct<-100*d$B03002_012E/d$B03002_001E
  d$private_pct<-100*d$DP03_0097E/d$DP03_0095E;d$public_pct<-100*d$DP03_0098E/d$DP03_0095E
  d$overlap_count_derived<-d$DP03_0097E+d$DP03_0098E-d$DP03_0096E
  if(any(d$overlap_count_derived<0)) stop("Published counts imply a negative coverage overlap.")
  d<-d[order(d$NAME),,drop=FALSE]
  h<-max(4,.65*nrow(d)+2)
  figure_pair(out,"nested_b03002",function(){
    par(mar=c(5,6,5.5,2),las=1);y<-seq_len(nrow(d))
    plot(NA,xlim=c(0,100),ylim=c(.5,nrow(d)+.5),yaxt="n",xlab="Percent of total population",ylab="",main="Mutually exclusive Hispanic-origin groups")
    rect(0,y-.25,d$not_hispanic_pct,y+.25,col="#174C67",border=NA)
    rect(d$not_hispanic_pct,y-.25,100,y+.25,col="#DCA34A",border=NA)
    rect(d$not_hispanic_pct,y-.25,100,y+.25,density=16,angle=45,col="#704917")
    axis(2,at=y,labels=d$NAME);legend("top",inset=c(0,-.04),legend=c("Not Hispanic or Latino","Hispanic or Latino (hatched)"),fill=c("#174C67","#DCA34A"),horiz=TRUE,bty="n",xpd=NA,cex=.72)
  },height=h)
  figure_pair(out,"nested_dp03",function(){
    par(mar=c(5,6,5.5,2),las=1);y<-seq_len(nrow(d));mx<-max(d$private_pct,d$public_pct)*1.15
    plot(NA,xlim=c(0,mx),ylim=c(.5,nrow(d)+.5),yaxt="n",xlab="Percent of civilian noninstitutionalized population",ylab="",main="Overlapping health-insurance coverage types")
    rect(0,y-.35,d$private_pct,y-.05,col="#174C67",border=NA)
    rect(0,y+.05,d$public_pct,y+.35,col="#DCA34A",border=NA)
    rect(0,y+.05,d$public_pct,y+.35,density=16,angle=45,col="#704917")
    axis(2,at=y,labels=d$NAME);legend("top",inset=c(0,-.04),legend=c("Private coverage","Public coverage (hatched)"),fill=c("#174C67","#DCA34A"),horiz=TRUE,bty="n",xpd=NA,cex=.75)
  },height=h)
  cols<-c("NAME",intersect(c("state","year"),names(d)),nested_b,nested_d,"not_hispanic_pct","hispanic_pct","private_pct","public_pct","overlap_count_derived")
  result<-d[cols]
  desc<-"2024 ACS category examples: B03002 Hispanic and non-Hispanic origin groups partition total population; race groups are nested within non-Hispanic origin. DP03 private and public coverage overlap and must not be stacked or summed as a partition. The CSV/HTML retain all original counts, denominators, shares and derived overlap for review."
  component_outputs(result,out,"nested_categories_acs","ACS nested and overlapping categories",desc,list(source_mode=source,year=year,states=arr(d$NAME),category_relationships=arr(c("B03002: partition with nested subgroups","DP03: overlapping coverage types")),api_key_saved=FALSE))
  result
}

prepare_time <- function(df,years,required) {
  need(df,c(required,"year"));yy<-num(df$year)
  if(anyNA(yy)||any(!is.finite(yy))||any(yy!=trunc(yy))) stop("Input year must be a whole number.")
  df$year<-yy;df<-df[df$year %in% years,,drop=FALSE]
  if(!all(years %in% df$year)) stop("Missing requested release year.")
  df
}
factor_to_2024 <- function(year) {
  factors<-c("2021"=1.08091182,"2022"=1.04125145,"2023"=1.02937903)
  value<-1
  if(year<2024) for(y in seq.int(year,2023)) value<-value*factors[[as.character(y)]]
  value
}
line_calendar_grid <- function(d,years) {
  calendar<-data.frame(year=seq.int(min(years),max(years)))
  merge(calendar,d,by="year",all.x=TRUE,sort=TRUE)
}
run_time <- function(chart,d,states,years,out,source,input_file) {
  if(chart=="area_chart") {
    if(anyDuplicated(years)||any(!years %in% 2021:2024)) stop("Area years must be unique releases from 2021 to 2024.")
    years<-sort(years)
  }else if(chart=="line_graph") {
    years<-sort(unique(years));if(any(!years %in% 2021:2024)) stop("Validate comparison factors before extending years.")
  }else {
    if(anyDuplicated(years)||is.unsorted(years)||length(years)<2||any(!years %in% c(2010:2019,2021:2024))) stop("Stacked years must be unique, increasing and supported; 2020 excluded.")
    wanted<-vapply(states,function(s){
      match<-match(tolower(s),tolower(names(states_fips)))
      fips<-if(!is.na(match)) states_fips[[match]] else histogram_helpers$pad_identifier(s,2)
      if(!fips %in% states_fips) stop("Unsupported state name or FIPS.")
      fips
    },character(1));wanted<-unique(wanted);states<-names(states_fips)[match(wanted,states_fips)]
  }
  if(!length(years)||any(!is.finite(years))||any(years!=trunc(years))) stop("Invalid release years.")
  if(chart!="line_graph" && any(diff(years)!=1)) stop("Filled areas require consecutive annual periods.")
  if(!length(states)||anyDuplicated(if(chart=="line_graph") tolower(states) else states)) stop("Choose unique states.")
  vars<-switch(chart,area_chart=c("B17001_001E","B17001_002E","B17001_002M"),line_graph=c("B19013_001E","B19013_001M"),stacked_area=c("B01001_001E","B01001_002E","B01001_026E","B01001_002M","B01001_026M"))
  d<-prepare_time(d,years,c("NAME","state",vars))
  if(chart=="stacked_area") {
    fips<-histogram_helpers$pad_identifier(if("state_fips" %in% names(d)) d$state_fips else d$state,2)
    empty<-!grepl("[1-9]",fips);fips[empty]<-unname(states_fips[d$NAME[empty]])
    if(anyNA(fips)||any(!fips %in% states_fips)||any(names(states_fips)[match(fips,states_fips)]!=d$NAME)) stop("Incorrect state FIPS/name.")
    d$state<-fips
  }
  selected<-if(chart=="line_graph") tolower(d$NAME) %in% tolower(states) else d$NAME %in% states
  d<-d[selected,,drop=FALSE]
  found<-unique(paste(if(chart=="line_graph") tolower(d$NAME) else d$NAME,d$year))
  expected<-as.vector(outer(if(chart=="line_graph") tolower(states) else states,years,paste))
  if(!setequal(found,expected)||anyDuplicated(paste(d$NAME,d$year))) stop("State-year grid is missing or duplicated.")
  d<-d[order(d$NAME,d$year),,drop=FALSE]
  if(chart=="area_chart") {
    # Match int() on pandas-inferred numerical CSV/DataFrame values.
    for(v in vars) {
      d[[v]]<-trunc(num(d[[v]]))
    }
    d<-numeric_columns(d,vars)
    if(any(d$B17001_002E>d$B17001_001E)||any(d$B17001_002M>=100000000)) stop("Invalid poverty estimate/universe/MOE.")
    result<-data.frame(state=d$NAME,year=d$year,persons_below_poverty=d$B17001_002E,poverty_status_universe=d$B17001_001E,moe_90=d$B17001_002M,lower_90_display=pmax(0,d$B17001_002E-d$B17001_002M),upper_90=d$B17001_002E+d$B17001_002M,source=paste0("https://api.census.gov/data/",d$year,"/acs/acs1"),table="B17001")
    stem<-"area_chart";csv<-"area_chart_data.csv";html<-"area_chart_table.html";alt<-"area_chart_alt_text.txt"
    desc<-"Small-multiple ACS 1-Year poverty count areas begin at zero and share one vertical scale. Panels are not additive. Published 90% MOEs and poverty universes accompany the counts; changes have not been significance-tested."
    meta<-list(dataset="ACS 1-year Detailed Tables",table="B17001",measure="B17001_002E",moe="B17001_002M",states=arr(states),years=arr(years),output_directory=normalizePath(out),credentials_included=FALSE,execution_mode=source,input_metadata=source_metadata(source,input_file),manual_508_testing="not performed by code")
    figure_pair(out,stem,function(){
      par(mfrow=c(length(states),1),mar=c(3,6,2,2),oma=c(3,0,2,0),las=1);top<-max(result$persons_below_poverty)*1.12
      for(s in states) {
        p<-result[result$state==s,];plot(p$year,p$persons_below_poverty,type="n",ylim=c(0,if(top>0)top else 1),xaxt="n",xlab="",ylab="People (count)",main=s)
        polygon(c(p$year,rev(p$year)),c(p$persons_below_poverty,rep(0,nrow(p))),col="#BDD7E7",border=NA);lines(p$year,p$persons_below_poverty,type="o",col="#174C67",pch=19);axis(1,at=years)
      };mtext("ACS 1-year release year",side=1,outer=TRUE,line=.5);mtext("ACS B17001 counts. Published 90% MOEs are in the table; no significance test.",side=1,outer=TRUE,line=1.8,cex=.65)
    },height=3.1*length(states)+1)
    shown<-result[c("state","year","persons_below_poverty","moe_90","poverty_status_universe")]
  }else if(chart=="line_graph") {
    convert<-function(x){n<-num(x);n[!is.finite(n)|is.na(n)|n<0]<-NA_real_;trunc(n)}
    estimate<-convert(d$B19013_001E);moe<-convert(d$B19013_001M);factor<-vapply(d$year,factor_to_2024,numeric(1))
    result<-data.frame(year=d$year,state=d$NAME,fips=d$state,estimate_release_dollars=estimate,moe_90_release_dollars=moe,to_2024_factor=factor,estimate_2024_dollars=estimate*factor,moe_90_2024_dollars=moe*factor,source_url="analyst-provided")
    stem<-"linegraph_acs_income";csv<-"linegraph_acs_income_2024_dollars.csv";html<-"linegraph_accessible_table.html";alt<-"linegraph_alt_text.txt"
    desc<-"Median household income by state in 2024 dollars. Separate ACS 1-Year releases use the same adjacent-year R-CPI-U-RS comparison multipliers as Python. Missing values and skipped releases break the line. The table retains original and converted estimates/MOEs; no significance test is performed."
    meta<-list(dataset="ACS 1-year detailed tables B19013",years=arr(years),states=arr(states),source_urls=arr(rep("analyst-provided",length(years))),price_year=2024,inflation_index="R-CPI-U-RS, Census ACS comparison factors",adjacent_factors=list("2021"=1.08091182,"2022"=1.04125145,"2023"=1.02937903),factor_sources=arr(paste0("https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data/",2022:2024,".html")),checks=list(unique_state_year=TRUE,positive_factors=TRUE,nonnegative_valid_moes=TRUE),limitations=arr(c("2020 standard ACS 1-year excluded","Adjacent ACS periods share reference months","MOEs plotted in table only; no significance tests","Public data; manual accessibility testing of published page required")))
    meta<-c(meta,source_metadata(source,input_file))
    figure_pair(out,stem,function(){
      par(mar=c(5,6,3,2),oma=c(2,0,0,0),las=1);yrange<-range(result$estimate_2024_dollars,na.rm=TRUE)
      if(!all(is.finite(yrange))) yrange<-c(0,1)
      plot(NA,xlim=range(years),ylim=yrange,xlab="ACS 1-year release",ylab="Median household income (2024 dollars)",main="State income estimates in 2024 dollars",xaxt="n");axis(1,at=seq.int(min(years),max(years)))
      geos<-sort(unique(result$state));colors<-rep(c("#174C67","#B96C2A","#4A6B46","#70468C"),length.out=length(geos))
      for(i in seq_along(geos)) {p<-line_calendar_grid(result[result$state==geos[i],],years);lines(p$year,p$estimate_2024_dollars,type="o",col=colors[i],lty=(i-1)%%4+1,pch=(i-1)%%7+1)}
      legend("topleft",geos,col=colors,lty=(seq_along(geos)-1)%%4+1,pch=(seq_along(geos)-1)%%7+1,bty="n",cex=.75)
      mtext("ACS 1-Year B19013; comparison factors match Python. MOEs in table; no significance test.",side=1,outer=TRUE,line=.3,cex=.65)
    },height=6.2)
    shown<-result
  }else {
    d<-numeric_columns(d,vars,integer=TRUE)
    if(any(d$B01001_001E<=0)||any(d$B01001_002E+d$B01001_026E!=d$B01001_001E)) stop("Male plus female must equal positive total.")
    result<-data.frame(state=d$NAME,state_fips=d$state,year=d$year,source_url="analyst-provided",d[vars],male_pct=100*d$B01001_002E/d$B01001_001E,female_pct=100*d$B01001_026E/d$B01001_001E,check.names=FALSE)
    csv<-"stacked_area_acs_data.csv";html<-"stacked_area_data_table.html";alt<-NULL
    desc<-"ACS 1-Year B01001 population counts: male and female form an exclusive and exhaustive partition. Male is the lower solid area; female is the upper hatched area. Panels share a zero-based population scale. Published sex MOEs are in the table; changes are not significance-tested."
    for(s in states) {
      p<-result[result$state==s,];slug<-tolower(gsub(" ","_",s));stem<-paste0("stacked_area_",slug)
      figure_pair(out,stem,function(){
        par(mar=c(5,6,4,2),oma=c(1.6,0,0,0),las=1)
        plot(NA,xlim=range(years),ylim=c(0,max(result$B01001_001E)/1e6*1.12),xlab="ACS 1-year release year",ylab="Population (millions)",main=paste(s,"population by sex"),xaxt="n");axis(1,at=years)
        x<-p$year;m<-p$B01001_002E/1e6;t<-p$B01001_001E/1e6
        polygon(c(x,rev(x)),c(m,rep(0,nrow(p))),col="#23607B",border=NA)
        polygon(c(x,rev(x)),c(t,rev(m)),col="#E2B26B",border=NA)
        polygon(c(x,rev(x)),c(t,rev(m)),density=16,angle=45,col="#71512C")
        lines(x,t,col="#252525",lwd=1.7)
        legend("topleft",c("Male","Female (hatched)"),fill=c("#23607B","#E2B26B"),border=NA,bty="n",cex=.75)
        legend("topright","Total",col="#252525",lty=1,lwd=1.7,bty="n",cex=.75)
        mtext("ACS 1-Year B01001. Counts are estimates; published sex MOEs are in the table.",side=1,outer=TRUE,line=.2,cex=.65)
      },width=9.5,height=5.8)
      writeLines(paste(s,desc),file.path(out,paste0(stem,"_alt.txt")),useBytes=TRUE)
    }
    meta<-list(source="U.S. Census Bureau ACS 1-Year Detailed Table B01001",years=arr(years),states=arr(states),categories="male/female; exclusive, exhaustive partition of total",total_reconciliation="passed",unit="population count, millions for chart",api_key_saved=FALSE,input_metadata=source_metadata(source,input_file),note="All outputs require source and accessibility review before publication.")
    shown<-result[c("state","year",vars,"male_pct","female_pct")]
    names(shown)<-c("state","year","Total population estimate","Male estimate","Female estimate","Male MOE (90%)","Female MOE (90%)","Male share (%)","Female share (%)")
  }
  write_data(result,file.path(out,csv));write_html(file.path(out,html),paste("ACS",chart,"data"),desc,list("Source values and derived measures"=shown))
  if(!is.null(alt)) writeLines(desc,file.path(out,alt),useBytes=TRUE)
  meta$r<-R.version.string
  name<-switch(chart,area_chart="area_chart_manifest.json",line_graph="linegraph_manifest.json",stacked_area="execution_manifest.json")
  write_json(meta,file.path(out,name))
  result
}

run_example <- function(chart,source="csv",input_file=NULL,dataframe=NULL,states=NULL,years=2021:2024,year=2024,mode="percent",output_dir=paste0("./",chart,"_outputs")) {
  if(length(year)!=1 || !is.finite(year)||year!=trunc(year)) stop("Release year must be a whole number.")
  source<-tolower(trimws(source));out<-path.expand(output_dir);dir.create(out,recursive=TRUE,showWarnings=FALSE)
  old<-options(scipen=999);on.exit(options(old),add=TRUE)
  if(chart=="boxplot") return(invisible(run_boxplot(source,input_file,dataframe,states,year,out)))
  df<-load_saved(source,input_file,dataframe)
  if(chart %in% c("bubble_chart","scatter_plot")) return(invisible(run_relationship(chart,df,states,out,source,input_file)))
  if(is.null(states)) states<-switch(chart,area_chart=c("Florida","Georgia","Virginia"),line_graph=c("Florida","Georgia","Maryland","Texas","Virginia"),c("Florida","Georgia"))
  if(chart %in% c("area_chart","line_graph","stacked_area")) return(invisible(run_time(chart,df,states,num(years),out,source,input_file)))
  df<-select_components(df,states,year)
  result<-switch(chart,uncertainty=run_uncertainty(df,out,source,year),population_pyramid=run_pyramid(df,out,source,year,mode),nested_categories=run_nested(df,out,source,year),stop("Unknown chart."))
  invisible(result)
}

toolkit_main <- function(chart,args=commandArgs(trailingOnly=TRUE)) {
  if(any(args %in% c("--help","-h"))) {
    cat("Saved-data R",chart,"\n--source csv --input-file INPUT.csv --states Florida,Georgia --out FOLDER\n",
        "Time series: --years 2021,2022,2023,2024. Components: --year 2024; pyramid: --mode percent|count.\n",
        "Relationships also use --input; Boxplot uses --states Florida Georgia --output-dir FOLDER.\n",
        "CSV and R data.frame only. No network, CRAN installation, or API key.\n",sep=" ");return(invisible(NULL))
  }
  config<-list(chart=chart,source="csv");i<-1L
  fields<-c("--source"="source","--input-file"="input_file","--input"="input_file","--out"="output_dir","--output-dir"="output_dir","--year"="year","--mode"="mode","--years"="years")
  while(i<=length(args)) {
    flag<-args[i]
    if(flag=="--states") {
      j<-i+1L;while(j<=length(args)&&!startsWith(args[j],"--"))j<-j+1L
      if(j==i+1L) stop("--states needs values.")
      config$states<-trimws(unlist(strsplit(args[seq.int(i+1L,j-1L)],",",fixed=TRUE)));config$states<-config$states[nzchar(config$states)];i<-j
    }else {
      if(!flag %in% names(fields)||i==length(args)) stop(paste("Unknown argument or missing value:",flag))
      config[[fields[[flag]]]]<-args[i+1L];i<-i+2L
    }
  }
  # Exact keys prevent R's $ partial matching from treating years as year.
  if("years" %in% names(config)) config$years<-num(strsplit(config[["years"]],",",fixed=TRUE)[[1]])
  if("year" %in% names(config)) config$year<-num(config[["year"]])
  do.call(run_example,config)
  cat("Created",chart,"outputs from",config$source,"input.\n")
}
