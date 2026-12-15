use crawlora_target::{Client, ModelTargetSearchResponseDoc, TargetSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .target
        .search(TargetSearchParams {
            q: Some("coffee".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelTargetSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
