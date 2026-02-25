# PRISMA 2020 Flow Diagram
# Run from scripts/ directory: Rscript 00_prisma_flow_diagram.R

if (!require("PRISMA2020")) install.packages("PRISMA2020")
library(PRISMA2020)

output_dir <- "../output/figures"
if (!dir.exists(output_dir)) dir.create(output_dir, recursive = TRUE)

# Load template and fill in data
prisma_data <- read.csv(system.file("extdata", "PRISMA.csv", package = "PRISMA2020"))

# Identification
prisma_data$n[prisma_data$data == "database_results"] <- 5147
prisma_data$n[prisma_data$data == "database_specific_results"] <- "PubMed (n = ); MEDLINE via Ovid (n = ); Web of Science (n = )"
prisma_data$n[prisma_data$data == "duplicates"] <- 1998
prisma_data$n[prisma_data$data == "excluded_automatic"] <- 0
prisma_data$n[prisma_data$data == "excluded_other"] <- 0

# Screening
prisma_data$n[prisma_data$data == "records_screened"] <- 3149
prisma_data$n[prisma_data$data == "records_excluded"] <- 3066

# Full-text
prisma_data$n[prisma_data$data == "dbr_sought_reports"] <- 83
prisma_data$n[prisma_data$data == "dbr_notretrieved_reports"] <- 0
prisma_data$n[prisma_data$data == "dbr_assessed"] <- 83

exclusion_reasons <- paste(
  "No PGHD, 33",
  "No pre-care process, 12",
  "Wrong publication type, 7",
  "Uncommon sensor, 6",
  "No explicit use of Artificial Intelligence (AI), 5",
  "Does not describe the development or evaluation of a distinct and real AI application, 4",
  "No outcomes mentioned, 1",
  "Duplicate paper, 1",
  "Non-elective care, 1",
  sep = "; "
)
prisma_data$n[prisma_data$data == "dbr_excluded"] <- exclusion_reasons

# Included
prisma_data$n[prisma_data$data == "new_studies"] <- 21
prisma_data$boxtext[prisma_data$data == "new_studies"] <- "Studies included in review"
prisma_data$n[prisma_data$data == "new_reports"] <- NA
prisma_data$n[prisma_data$data == "total_studies"] <- 21
prisma_data$boxtext[prisma_data$data == "total_studies"] <- "Studies included in review"
prisma_data$n[prisma_data$data == "total_reports"] <- NA

# Unused fields
prisma_data$n[prisma_data$data == "previous_studies"] <- 0
prisma_data$n[prisma_data$data == "previous_reports"] <- 0
prisma_data$n[prisma_data$data == "register_results"] <- NA
prisma_data$n[prisma_data$data == "website_results"] <- 0
prisma_data$n[prisma_data$data == "organisation_results"] <- 0
prisma_data$n[prisma_data$data == "citations_results"] <- 0
prisma_data$n[prisma_data$data == "other_sought_reports"] <- 0
prisma_data$n[prisma_data$data == "other_notretrieved_reports"] <- 0
prisma_data$n[prisma_data$data == "other_assessed"] <- 0
prisma_data$n[prisma_data$data == "other_excluded"] <- 0

prisma_data <- PRISMA_data(prisma_data)

# Generate flow diagram
prisma_plot <- PRISMA_flowdiagram(
  data = prisma_data,
  interactive = FALSE,
  previous = FALSE,
  other = FALSE,
  fontsize = 12,
  font = "Helvetica"
)

# Save outputs
PRISMA_save(prisma_plot, file.path(output_dir, "Figure_1_PRISMA_flow_diagram.pdf"), "pdf", TRUE)
PRISMA_save(prisma_plot, file.path(output_dir, "Figure_1_PRISMA_flow_diagram.png"), "png", TRUE)

cat("PRISMA flow diagram saved to", output_dir, "\n")
