# Risk of Bias Visualization using robvis
# Run from scripts/ directory: Rscript 12_robvis_figures.R

if (!require("robvis")) install.packages("robvis")
if (!require("ggplot2")) install.packages("ggplot2")
if (!require("tidyr")) install.packages("tidyr")
if (!require("dplyr")) install.packages("dplyr")

library(robvis)
library(ggplot2)
library(tidyr)
library(dplyr)

data_dir <- "../data"
output_dir <- "../output/figures"
dir.create(output_dir, showWarnings = FALSE, recursive = TRUE)

# Read PROBAST data
probast_data <- read.csv(file.path(data_dir, "probast_summary.csv"), stringsAsFactors = FALSE)
cat("Loaded", nrow(probast_data), "studies\n")

# Rename columns for display
colnames(probast_data) <- c("Study", "Participants", "Predictors", "Outcome", "Analysis", "Overall")
probast_data$Outcome[probast_data$Outcome == "Unclear"] <- "Some concerns"

# Traffic light plot
traffic_light <- rob_traffic_light(
  data = probast_data,
  tool = "Generic",
  colour = "cochrane",
  psize = 10
)

ggsave(file.path(output_dir, "probast_traffic_light.png"), traffic_light,
       width = 10, height = 14, dpi = 300, bg = "white")
ggsave(file.path(output_dir, "probast_traffic_light.pdf"), traffic_light,
       width = 10, height = 14)

# Summary bar chart
domains <- c("Participants", "Predictors", "Outcome", "Analysis", "Overall")
plot_data <- probast_data %>%
  select(all_of(domains)) %>%
  pivot_longer(cols = everything(), names_to = "Domain", values_to = "Rating") %>%
  group_by(Domain, Rating) %>%
  summarise(n = n(), .groups = "drop") %>%
  group_by(Domain) %>%
  mutate(total = sum(n), pct = round(100 * n / total, 0), label = paste0(n, " (", pct, "%)")) %>%
  ungroup()

plot_data$Domain <- factor(plot_data$Domain, levels = rev(domains))
plot_data$Rating <- factor(plot_data$Rating, levels = c("Low", "Some concerns", "High"))

cochrane_colors <- c("Low" = "#02C39A", "Some concerns" = "#F5D867", "High" = "#E64B35")

summary_plot <- ggplot(plot_data, aes(x = Domain, y = pct, fill = Rating)) +
  geom_bar(stat = "identity", position = "stack", width = 0.7) +
  geom_text(aes(label = label), position = position_stack(vjust = 0.5), size = 3.5, color = "black") +
  scale_fill_manual(values = cochrane_colors, name = "Risk of Bias") +
  coord_flip() +
  labs(x = "", y = "Percentage of studies") +
  theme_minimal() +
  theme(legend.position = "bottom", panel.grid.major.y = element_blank(), panel.grid.minor = element_blank()) +
  scale_y_continuous(limits = c(0, 100), breaks = seq(0, 100, 25))

ggsave(file.path(output_dir, "probast_summary_bar.png"), summary_plot,
       width = 10, height = 6, dpi = 300, bg = "white")
ggsave(file.path(output_dir, "probast_summary_bar.pdf"), summary_plot,
       width = 10, height = 6)

cat("Done. Output in", output_dir, "\n")
